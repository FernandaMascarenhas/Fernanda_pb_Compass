import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.dynamicframe import DynamicFrame
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, BooleanType, ArrayType, DoubleType
from pyspark.sql.functions import explode

# Parâmetros do job
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Definindo o schema para o JSON específico para séries
schema = StructType([
    StructField("movie_results", ArrayType(StringType())),
    StructField("person_results", ArrayType(StringType())),
    StructField("tv_results", ArrayType(
        StructType([
            StructField("id", IntegerType()),
            StructField("name", StringType()),
            StructField("original_name", StringType()),
            StructField("genre_ids", ArrayType(IntegerType())),
            StructField("popularity", DoubleType()),
            StructField("first_air_date", StringType()),
            StructField("vote_average", DoubleType()),
            StructField("vote_count", IntegerType())
        ])
    )),
    StructField("tv_episode_results", ArrayType(StringType())),
    StructField("tv_season_results", ArrayType(StringType()))
])

# Carregar o JSON do S3 usando o schema definido e multiline para JSONs complexos
AmazonS3_node1731068627259 = spark.read.option("multiline", "true") \
    .schema(schema) \
    .json("s3://desafio-final-fer/Raw/TMDB/JSON/2024/10/27/series/")

# Explode a coluna "tv_results" para acessar dados individuais das séries
exploded_df = AmazonS3_node1731068627259.withColumn("tv", explode("tv_results"))

# Selecionar apenas as colunas relevantes do DataFrame explodido para séries
selected_df = exploded_df.select(
    "tv.id",
    "tv.name",
    "tv.original_name",
    "tv.genre_ids",
    "tv.popularity",
    "tv.first_air_date",
    "tv.vote_average",
    "tv.vote_count"
)

# Converte para DynamicFrame para gravação no Glue
dynamic_frame = DynamicFrame.fromDF(selected_df, glueContext, "dynamic_frame")

# Script generated for node Amazon S3
AmazonS3_node1731068632342 = glueContext.write_dynamic_frame.from_options(
    frame=dynamic_frame, 
    connection_type="s3", 
    format="glueparquet", 
    connection_options={"path": "s3://desafio-final-fer/Trusted/series_json/", "partitionKeys": []}, 
    format_options={"compression": "snappy"}, 
    transformation_ctx="AmazonS3_node1731068632342"
    )

job.commit()