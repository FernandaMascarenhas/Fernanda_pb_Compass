import boto3

# Inicializar a sessão boto3
s3 = boto3.client('s3')

# Nome do arquivo local e do bucket
file_name = '../etapa-1/pos-graduacao.csv'
bucket_name = 'pos-grad-sprint5'
s3_key = 'pos-graduacao.csv'  # Caminho do arquivo no bucket

# Carregar o arquivo para o S3
s3.upload_file(file_name, bucket_name, s3_key)

print(f'{file_name} foi carregado para o bucket {bucket_name}.')
