import os
import boto3
from datetime import datetime

# Caminhos dos arquivos
local_files = [
    '/app/Desafio/etapa-1/movies_filtrado2.csv',
    '/app/Desafio/etapa-1/series_filtrado2.csv'
]

# Configuração do cliente boto3
s3_client = boto3.client('s3')
bucket_name = 'desafio-final-fer'
current_date = datetime.now().strftime('%Y/%m/%d')

# Loop para realizar upload de cada arquivo
for local_file in local_files:
    try:
        # Extrair o nome do arquivo sem o caminho completo
        file_name = os.path.basename(local_file)
        
        # Definir a chave (caminho no S3)
        if "movies" in file_name.lower():
            s3_key = f'Raw/Local/CSV/Movies/{current_date}/{file_name}'
        elif "series" in file_name.lower():
            s3_key = f'Raw/Local/CSV/Series/{current_date}/{file_name}'
        
        # Upload do arquivo para o S3
        s3_client.upload_file(local_file, bucket_name, s3_key)
        print(f"Upload realizado com sucesso: {local_file} -> s3://{bucket_name}/{s3_key}")
    
    except Exception as e:
        print(f"Erro ao fazer upload do arquivo {local_file}: {e}")
