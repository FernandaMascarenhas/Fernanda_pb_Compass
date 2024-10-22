# Utilizar imagem base com Python
FROM python:3.9-slim

# Diretório de trabalho no container
WORKDIR /app

# Copiar arquivos locais para o container
COPY . /app

# Instalar as dependências (boto3)
RUN pip install boto3

# Comando padrão ao rodar o container
CMD ["python", "upload_csv_to_s3.py"]
