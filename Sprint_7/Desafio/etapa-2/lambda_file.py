from botocore.exceptions import ClientError
from dotenv import load_dotenv
from datetime import date
import requests
import boto3
import json
import os
import pandas as pd
import time

# Função para extrair IDs do IMDb a partir de um arquivo CSV
def extract_imdb_ids(csv_path):
    """
    Lê IDs do IMDb da coluna 'id' de um arquivo CSV.
    Args:
        csv_path (str): Caminho do arquivo CSV.
    Returns:
        list: Lista de IDs do IMDb.
    """
    df = pd.read_csv(csv_path)
    if 'id' not in df.columns:
        raise ValueError("A coluna 'id' não está presente no CSV.")
    
    return df['id'].tolist()

# Função para fazer requisições à API do TMDB usando IDs do IMDb
import sys

# Função para fazer requisições à API do TMDB usando IDs do IMDb
def fetch_tmdb_data(url, headers, imdb_ids, max_records=100, max_size_mb=10):
    """
    Faz requisições à API do TMDB usando IDs do IMDb e agrupa em arquivos JSON.
    Args:
        url (str): URL base da API do TMDB.
        headers (dict): Cabeçalhos HTTP, incluindo autenticação.
        imdb_ids (list): Lista de IDs do IMDb.
        max_records (int): Máximo de registros por arquivo JSON.
        max_size_mb (int): Tamanho máximo de cada arquivo JSON em MB.
    Returns:
        list: Lista de JSONs, cada um com até 'max_records' registros e limite de 'max_size_mb' MB.
    """
    data_batches = []
    batch = []
    batch_size = 0  # Tamanho do batch em bytes

    for idx, imdb_id in enumerate(imdb_ids, start=1):
        res = requests.get(f"{url}{imdb_id}?external_source=imdb_id", headers=headers)
        
        if res.status_code == 200:
            record = res.json()
            record_size = sys.getsizeof(json.dumps(record, ensure_ascii=False).encode('utf-8'))

            # Verificar se o tamanho do batch ou o número de registros ultrapassa os limites
            if batch_size + record_size > max_size_mb * 1024 * 1024 or len(batch) >= max_records:
                # Adicionar o batch atual a data_batches e resetar batch e batch_size
                data_batches.append(json.dumps(batch, indent=4, ensure_ascii=False))
                batch = []
                batch_size = 0

            # Adicionar o registro ao batch atual
            batch.append(record)
            batch_size += record_size
            print(f"Dados do ID {imdb_id} extraídos com sucesso")
        else:
            print(f"ERRO ao extrair ID {imdb_id} - Status: {res.status_code}")
        
        # Espera entre requisições para evitar sobrecarga
        time.sleep(0.5)

    # Adicionar o último batch, se houver registros pendentes
    if batch:
        data_batches.append(json.dumps(batch, indent=4, ensure_ascii=False))

    return data_batches


# Função para carregar dados para o S3
def upload_to_s3(bucket, data, base_path, s3_client):
    """
    Envia arquivos JSON ao S3.
    Args:
        bucket (str): Nome do bucket no S3.
        data (list): Lista de dados JSON a serem enviados.
        base_path (str): Caminho base do arquivo no bucket.
        s3_client (boto3.client): Cliente S3.
    """
    for idx, json_data in enumerate(data, start=1):
        obj_name = f"{base_path}/data_batch_{idx}.json"
        
        try:
            s3_client.put_object(
                Body=json_data,
                Bucket=bucket,
                Key=obj_name
            )
            print(f"Arquivo {obj_name} enviado com sucesso para o S3.")
        except ClientError as e:
            print(f"Erro ao enviar {obj_name}: {e}")

# Função principal
def main():
    load_dotenv()
    tmdb_auth = os.getenv('TMDB_KEY')
    bucket_name = os.getenv('BUCKET_NAME')


    # Definindo a URL base da API e os headers de autenticação
    url = "https://api.themoviedb.org/3/find/"
    headers = {
        "Authorization": f"Bearer {tmdb_auth}",
        "accept": "application/json"
    }

    # Configurações do cliente S3
    on_lambda = os.getenv('ON_LAMBDA', 'False').lower() == 'true'
    s3_client = boto3.client(
        's3',
        aws_access_key_id=os.getenv('AWS_PUB_KEY'),
        aws_secret_access_key=os.getenv('AWS_SEC_KEY'),
        aws_session_token=os.getenv('AWS_SESSION_TOKEN')
    ) if not on_lambda else boto3.client('s3')

    # Caminho para armazenamento no bucket com base na data atual
    today = date.today()
    base_path = f"Raw/TMDB/JSON/{today.year}/{today.month}/{today.day}"

    # Extraindo IDs de filmes e séries a partir dos CSVs
    imdb_ids_movies = extract_imdb_ids('./movies_filtrado.csv')
    imdb_ids_series = extract_imdb_ids('./series_filtrado.csv')

    # Requisitando dados para filmes e séries
    movie_data_batches = fetch_tmdb_data(url, headers, imdb_ids_movies)
    series_data_batches = fetch_tmdb_data(url, headers, imdb_ids_series)

    # Enviando os dados para o S3
    upload_to_s3(bucket_name, movie_data_batches, f"{base_path}/movies", s3_client)
    upload_to_s3(bucket_name, series_data_batches, f"{base_path}/series", s3_client)

    print("Dados de filmes e séries enviados com sucesso ao S3.")

if __name__ == '__main__':
    main()
