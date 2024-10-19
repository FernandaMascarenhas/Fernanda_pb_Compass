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

# 4.2 - Funções de agregação: Média de anos de existência e quantidade total de programas
def agregar_dados(df):
    # Calcula o ano de existência dos programas
    df['ANOS_EXISTENCIA'] = df['AN_BASE'] - df['AN_INICIO_PROGRAMA']
    
    # Agrupa por área de conhecimento e região, aplicando as funções de agregação
    df_aggregated = df.groupby(['NM_AREA_CONHECIMENTO', 'NM_REGIAO']).agg(
        MEDIA_ANOS_EXISTENCIA=('ANOS_EXISTENCIA', 'mean'),  # Média de anos de existência
        TOTAL_PROGRAMAS=('NM_PROGRAMA_IES', 'count')  # Quantidade total de programas
    ).reset_index()

    return df_aggregated

# 4.3 - Função Condicional: Indica se a sigla da instituição começa com 'U'
def adicionar_condicional(df):
    # Criar uma nova coluna com 'Sim' se a sigla começar com 'U', e 'Não' caso contrário
    df['INSTITUICAO'] = df['SG_ENTIDADE_ENSINO'].apply(lambda x: 'Sim' if x.startswith('U') else 'Não')
    
    return df

# Chamando a função para carregar o CSV no DataFrame
df = read_csv_from_s3(bucket_name, file_key)

# Aplicando o filtro ao DataFrame
df_filtrado = filtrar_programas(df)

# Aplicando a agregação no DataFrame filtrado
df_agregado = agregar_dados(df_filtrado)

# 4.3 - Aplicando a função condicional para adicionar a coluna 'INSTITUICAO'
df_filtrado = adicionar_condicional(df_filtrado)

# Visualizando o DataFrame após adicionar a coluna condicional
print(df_filtrado[['SG_ENTIDADE_ENSINO', 'INSTITUICAO']].head())