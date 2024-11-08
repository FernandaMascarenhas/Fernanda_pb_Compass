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

# Definindo o schema para o JSON complexo
schema = StructType([
    StructField("movie_results", ArrayType(
        StructType([
            StructField("id", IntegerType()),
            StructField("title", StringType()),
            StructField("original_title", StringType()),
            StructField("genre_ids", ArrayType(IntegerType())),
            StructField("popularity", DoubleType()),
            StructField("release_date", StringType()),
            StructField("vote_average", DoubleType()),
            StructField("vote_count", IntegerType())
        ])
    )),
    StructField("person_results", ArrayType(StringType())),
    StructField("tv_results", ArrayType(StringType())),
    StructField("tv_episode_results", ArrayType(StringType())),
    StructField("tv_season_results", ArrayType(StringType()))
])

# Carregar o JSON do S3 usando o schema definido e multiline para JSONs complexos
AmazonS3_node1731067634284 = spark.read.option("multiline", "true") \
    .schema(schema) \
    .json("s3://desafio-final-fer/Raw/TMDB/JSON/2024/10/27/movies/")

# Explode a coluna "movie_results" para acessar dados individuais
exploded_df = AmazonS3_node1731067634284.withColumn("movie", explode("movie_results"))

# Selecionar apenas as colunas relevantes do DataFrame explodido
selected_df = exploded_df.select(
    "movie.id",
    "movie.title",
    "movie.original_title",
    "movie.genre_ids",
    "movie.popularity",
    "movie.release_date",
    "movie.vote_average",
    "movie.vote_count"
)

# Converte para DynamicFrame para gravação no Glue
dynamic_frame = DynamicFrame.fromDF(selected_df, glueContext, "dynamic_frame")

# Script generated for node Amazon S3
AmazonS3_node1731067782560 = glueContext.write_dynamic_frame.from_options(
    frame=dynamic_frame, 
    connection_type="s3", 
    format="glueparquet", 
    connection_options={"path": "s3://desafio-final-fer/Trusted/movies_json/", "partitionKeys": []}, 
    format_options={"compression": "snappy"}, 
    transformation_ctx="AmazonS3_node1731067782560"
    )

job.commit()