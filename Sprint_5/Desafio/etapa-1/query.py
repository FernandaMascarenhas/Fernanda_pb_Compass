import boto3

# Inicializando o cliente S3
s3_client = boto3.client('s3')

# Função para realizar a consulta S3 Select
def run_s3_select(bucket_name, file_key):
    query = """
    SELECT 
        AVG(CAST(2024 - CAST(s."AN_INICIO_PROGRAMA" AS INT) AS FLOAT)) AS avg_years_existence,
        COUNT(s."CD_PROGRAMA_IES") AS total_programs,
        s."NM_AREA_CONHECIMENTO" AS area_of_knowledge,
        s."NM_REGIAO" AS region,
        CASE 
            WHEN CAST(s."AN_INICIO_PROGRAMA" AS INT) > 2015 THEN 'Novo'
            ELSE 'Antigo'
        END AS program_age, -- Função condicional
        YEAR(CURRENT_DATE) - CAST(s."AN_INICIO_PROGRAMA" AS INT) AS years_since_start -- Função de data
    FROM S3Object s
    WHERE 
        CAST(s."AN_INICIO_PROGRAMA" AS INT) > 2010
        AND s."DS_SITUACAO_PROGRAMA" = 'Ativo'
        AND (
            s."NM_MODALIDADE_PROGRAMA" = 'Presencial'
            OR s."SG_ENTIDADE_ENSINO" LIKE 'U%'
        )
        AND s."DS_DEPENDENCIA_ADMINISTRATIVA" = 'Pública'
    GROUP BY 
        s."NM_AREA_CONHECIMENTO", 
        s."NM_REGIAO",
        program_age -- Incluímos o novo campo da função condicional no GROUP BY
    """

    # Executando a consulta S3 Select
    response = s3_client.select_object_content(
        Bucket=bucket_name,
        Key=file_key,
        ExpressionType='SQL',
        Expression=query,
        InputSerialization={'CSV': {"FileHeaderInfo": "Use", 'FieldDelimiter': ';'}},
        OutputSerialization={'JSON': {}}
    )
    
    # Processando os resultados
    for event in response['Payload']:
        if 'Records' in event:
            records = event['Records']['Payload'].decode('utf-8')
            print(records)
        elif 'Stats' in event:
            stats = event['Stats']['Details']
            print(f"Processed {stats['BytesProcessed']} bytes")

# Nome do bucket e do arquivo no S3
bucket_name = 'nome-do-seu-bucket'
file_key = 'pos-graduacao.csv'

# Executando a função
run_s3_select(bucket_name, file_key)
