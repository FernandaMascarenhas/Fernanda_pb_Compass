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
        response = s3.get_object(Bucket=bucket, Key=key)
        content = response['Body'].read().decode('ISO-8859-1')
        csv_content = StringIO(content)
        df = pd.read_csv(csv_content, delimiter=';')
        return df
    except Exception as e:
        print(f"Erro ao acessar o arquivo: {e}")
        return None

# Função para subir arquivos CSV no S3
def upload_to_s3(df, bucket, file_name):
    try:
        # Converte o DataFrame em CSV para ser enviado ao S3
        csv_buffer = StringIO()
        df.to_csv(csv_buffer, index=False, sep=';')
        
        # Sobe o arquivo CSV no bucket S3
        s3.put_object(Bucket=bucket, Key=file_name, Body=csv_buffer.getvalue())
        print(f"Arquivo {file_name} enviado para o S3 com sucesso.")
    except Exception as e:
        print(f"Erro ao enviar o arquivo {file_name} para o S3: {e}")

# Função de filtro (4.1) com dois operadores lógicos
def filtrar_programas(df):
    df_filtrado = df[
        (df['AN_INICIO_PROGRAMA'] > 2010) &  # Programas iniciados após 2010
        (df['DS_SITUACAO_PROGRAMA'] == 'EM FUNCIONAMENTO') &  # Programas ativos
        (
            (df['NM_MODALIDADE_PROGRAMA'] == 'ACADÊMICO') |  # Modalidade acadêmica
            (df['SG_ENTIDADE_ENSINO'].str.startswith('U'))  # Sigla da instituição começando com 'U'
        )
    ]
    return df_filtrado

# Função de agregação (4.2) para calcular a média de anos de existência e quantidade total de programas
def agregar_dados(df):
    df['ANOS_EXISTENCIA'] = df['AN_BASE'] - df['AN_INICIO_PROGRAMA']  # Calcula anos de existência
    df_aggregated = df.groupby(['NM_AREA_CONHECIMENTO', 'NM_REGIAO']).agg(
        MEDIA_ANOS_EXISTENCIA=('ANOS_EXISTENCIA', 'mean'),
        TOTAL_PROGRAMAS=('NM_PROGRAMA_IES', 'count')
    ).reset_index()
    return df_aggregated

# Função condicional (4.3)
def adicionar_condicional(df):
    df['INSTITUICAO'] = df['SG_ENTIDADE_ENSINO'].apply(lambda x: 'Sim' if x.startswith('U') else 'Não')
    return df

# Função de conversão (4.4) para converter a coluna DT_SITUACAO_PROGRAMA para datetime
def converter_data(df):
    df['DT_SITUACAO_PROGRAMA'] = pd.to_datetime(df['DT_SITUACAO_PROGRAMA'], format='%d%b%Y:%H:%M:%S', errors='coerce')
    return df

# Função de data (4.5) para calcular a diferença entre DT_SITUACAO_PROGRAMA e a data atual
def calcular_tempo_modalidade(df):
    df['TEMPO_MODALIDADE_ANOS'] = (pd.Timestamp.now() - df['DT_SITUACAO_PROGRAMA']).dt.days / 365
    return df

# Função principal
def processar_dados(bucket, file_key):
    df = read_csv_from_s3(bucket, file_key)

    if df is not None:
        df = converter_data(df)  # Converte a coluna de datas
        df = calcular_tempo_modalidade(df)  # Calcula a diferença de anos
        
        df_filtrado = filtrar_programas(df)  # Aplica os filtros
        df_agregado = agregar_dados(df_filtrado)  # Agrega os dados
        df_filtrado = adicionar_condicional(df_filtrado)  # Adiciona a coluna condicional

        return df_filtrado, df_agregado

# Função para processar e enviar os DataFrames ao S3
def salvar_e_subir_para_s3(bucket, df_filtrado, df_agregado):
    # Salvando e subindo o DataFrame filtrado
    upload_to_s3(df_filtrado, bucket, 'df_filtrado.csv')
    
    # Salvando e subindo o DataFrame agregado
    upload_to_s3(df_agregado, bucket, 'df_agregado.csv')

# Chamando a função principal
df_filtrado, df_agregado = processar_dados(bucket_name, file_key)

# Subindo os DataFrames gerados para o S3
if df_filtrado is not None and df_agregado is not None:
    salvar_e_subir_para_s3(bucket_name, df_filtrado, df_agregado)
