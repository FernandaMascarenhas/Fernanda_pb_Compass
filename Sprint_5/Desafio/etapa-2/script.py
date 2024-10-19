import boto3
import pandas as pd
from io import StringIO

# Configurando a sessão boto3
s3 = boto3.client('s3')

# Nome do bucket e do arquivo
bucket_name = 'pos-grad-sprint5'
file_key = 'pos-graduacao.csv'

# Função para acessar e carregar o arquivo CSV no DataFrame
def read_csv_from_s3(bucket, key):
    try:
        # Baixa o objeto do S3
        response = s3.get_object(Bucket=bucket, Key=key)
        
        # Lê o conteúdo do arquivo CSV
        content = response['Body'].read().decode('ISO-8859-1')
        
        # Usa StringIO para ler o CSV como uma string e carregar no Pandas DataFrame
        csv_content = StringIO(content)

        # Tenta ler o arquivo CSV
        df = pd.read_csv(csv_content, delimiter=';')  # Especificando o delimitador ';'
        
        return df  # Retorna o DataFrame carregado
        
    except Exception as e:
        print(f"Erro ao acessar o arquivo: {e}")
        return None

# 4.1 - Cláusula de filtro usando dois operadores lógicos
def filtrar_programas(df):
    # Filtrar por ano de início após 2010
    df_filtrado = df[
        (df['AN_INICIO_PROGRAMA'] > 2010) &  # Filtro por ano de início
        (df['DS_SITUACAO_PROGRAMA'] == 'EM FUNCIONAMENTO') &  # Filtro por programas ativos
        (
            (df['NM_MODALIDADE_PROGRAMA'] == 'ACADÊMICO') |  # Modalidade academico
            (df['SG_ENTIDADE_ENSINO'].str.startswith('U'))  # Sigla da instituição começando com 'U'
        )
    ]
    
    return df_filtrado


# Chamando a função para carregar o CSV no DataFrame
df = read_csv_from_s3(bucket_name, file_key)

# Aplicando o filtro ao DataFrame
df_filtrado = filtrar_programas(df)

# Exportando o DataFrame filtrado para um arquivo CSV
output_file = 'programas_filtrados.csv'
df_filtrado.to_csv(output_file, index=False, encoding='ISO-8859-1')  # Exporta sem índice

print(f"Arquivo CSV exportado: {output_file}")
