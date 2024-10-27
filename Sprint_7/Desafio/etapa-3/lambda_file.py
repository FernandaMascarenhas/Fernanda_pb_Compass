from botocore.exceptions import ClientError
from datetime import date
import requests
import boto3
import json
import os
import pandas as pd
import time

# Função para extrair IDs do IMDb a partir de um arquivo CSV
def extract_imdb_ids(csv_path):
    df = pd.read_csv(csv_path)
    if 'id' not in df.columns:
        raise ValueError("A coluna 'id' não está presente no CSV.")
    return df['id'].tolist()

# Função para fazer requisições à API do TMDB usando IDs do IMDb
def fetch_tmdb_data(url, headers, imdb_ids, max_records=100, max_size_mb=10):
    data_batches = []
    batch = []
    batch_size = 0

    for idx, imdb_id in enumerate(imdb_ids, start=1):
        res = requests.get(f"{url}{imdb_id}?external_source=imdb_id", headers=headers)
        
        if res.status_code == 200:
            record = res.json()
            record_size = len(json.dumps(record, ensure_ascii=False).encode('utf-8'))
            if batch_size + record_size > max_size_mb * 1024 * 1024 or len(batch) >= max_records:
                data_batches.append(json.dumps(batch, indent=4, ensure_ascii=False))
                batch = []
                batch_size = 0
            batch.append(record)
            batch_size += record_size
            print(f"Dados do ID {imdb_id} extraídos com sucesso")
        else:
            print(f"ERRO ao extrair ID {imdb_id} - Status: {res.status_code}")
        time.sleep(0.5)

    if batch:
        data_batches.append(json.dumps(batch, indent=4, ensure_ascii=False))

    return data_batches

# Função para carregar dados para o S3
def upload_to_s3(bucket, data, base_path, s3_client):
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

# Função principal da Lambda
def lambda_handler(event, context):
    tmdb_auth = os.getenv('TMDB_KEY')
    bucket_name = os.getenv('BUCKET_NAME')
    
    # Configuração do cliente S3
    s3_client = boto3.client('s3')

    # Caminhos no S3 para os arquivos CSV
    csv_key_movies = 'Raw/Local/CSV/Movies/2024/10/27/movies_filtrado2.csv'
    csv_key_series = 'Raw/Local/CSV/Series/2024/10/27/series_filtrado2.csv'

    # Caminho temporário na Lambda
    local_path_movies = '/tmp/movies_filtrado.csv'
    local_path_series = '/tmp/series_filtrado.csv'

    # Baixar o arquivo de filmes do S3 para a Lambda
    try:
        s3_client.download_file(bucket_name, csv_key_movies, local_path_movies)
        print(f"Arquivo movies_filtrado.csv baixado com sucesso.")
    except ClientError as e:
        print(f"Erro ao baixar movies_filtrado.csv: {e}")
        return

    # Baixar o arquivo de séries do S3 para a Lambda
    try:
        s3_client.download_file(bucket_name, csv_key_series, local_path_series)
        print(f"Arquivo series_filtrado.csv baixado com sucesso.")
    except ClientError as e:
        print(f"Erro ao baixar series_filtrado.csv: {e}")
        return

    # Agora você pode usar os arquivos locais para extrair IDs
    imdb_ids_movies = extract_imdb_ids(local_path_movies)
    imdb_ids_series = extract_imdb_ids(local_path_series)

    # O restante do código permanece o mesmo
    url = "https://api.themoviedb.org/3/find/"
    headers = {
        "Authorization": f"Bearer {tmdb_auth}",
        "accept": "application/json"
    }

    today = date.today()
    base_path = f"Raw/TMDB/JSON/{today.year}/{today.month}/{today.day}"

    movie_data_batches = fetch_tmdb_data(url, headers, imdb_ids_movies)
    series_data_batches = fetch_tmdb_data(url, headers, imdb_ids_series)

    upload_to_s3(bucket_name, movie_data_batches, f"{base_path}/movies", s3_client)
    upload_to_s3(bucket_name, series_data_batches, f"{base_path}/series", s3_client)

    print("Dados de filmes e séries enviados com sucesso ao S3.")
