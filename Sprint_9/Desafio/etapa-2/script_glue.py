import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.dynamicframe import DynamicFrame
import re
from pyspark.sql import functions as SqlFuncs
from pyspark.sql.functions import when, col

# Inicializar GlueContext
args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Carregar dados de movies
movies_csv = spark.read.parquet("s3://desafio-final-fer/Trusted/movies_csv/")
movies_json = spark.read.parquet("s3://desafio-final-fer/Trusted/movies_json/")

# Filtrar apenas registros que estão presentes em ambos
movies_combined = movies_csv.join(
    movies_json,
    (movies_csv["titulopincipal"] == movies_json["title"]) &
    (movies_csv["anolancamento"] == movies_json["release_date"].substr(1, 4)),
    how="inner"
)

# Selecionar e renomear colunas para a camada refined
movies_refined = movies_combined.select(
    movies_csv["id"].alias("imdb_id"),
    movies_json["id"].alias("tmdb_id"),
    movies_csv["titulopincipal"].alias("titulo_principal"),
    movies_csv["titulooriginal"].alias("titulo_original"),
    movies_csv["genero"],
    movies_csv["tempominutos"].alias("tempo_minutos"),
    movies_json["popularity"],
    movies_csv["notamedia"].alias("imdb_nota"),
    movies_json["vote_average"].alias("tmdb_nota"),
    movies_csv["numerovotos"].alias("imdb_votos"),
    movies_json["vote_count"].alias("tmdb_votos"),
    movies_csv["anolancamento"].alias("ano_lancamento"),
    movies_json["release_date"]
)

# Dimensão Gênero
dim_genero_movies = movies_refined.select("genero").distinct()
dim_genero_movies.write.mode("overwrite").parquet("s3://desafio-final-fer/Refined/movies/dim_genero/")

# Dimensão Tempo
dim_tempo_movies = movies_refined.select(
    col("ano_lancamento"),
    col("release_date").alias("data_lancamento")
).distinct()
dim_tempo_movies.write.mode("overwrite").parquet("s3://desafio-final-fer/Refined/movies/dim_tempo/")

# Dimensão Duração
dim_duracao_movies = movies_refined.withColumn(
    "faixa_duracao", when(col("tempo_minutos") < 90, "Curto")
    .when((col("tempo_minutos") >= 90) & (col("tempo_minutos") <= 120), "Médio")
    .otherwise("Longo")
).select("faixa_duracao").distinct()
dim_duracao_movies.write.mode("overwrite").parquet("s3://desafio-final-fer/Refined/movies/dim_duracao/")

# Dimensão Nota
dim_nota = movies_refined.withColumn(
    "media_nota", ((col("imdb_nota") + col("tmdb_nota")) / 2)
).select(
    col("imdb_id"),
    col("tmdb_id"),
    col("imdb_nota"),
    col("tmdb_nota"),
    col("media_nota"),
    col("imdb_votos"),
    col("tmdb_votos")
).distinct()
dim_nota.write.mode("overwrite").parquet("s3://desafio-final-fer/Refined/movies/dim_nota/")

# TABELA FATO
fato_movies = movies_refined.withColumn(
    "media_nota", ((col("imdb_nota") + col("tmdb_nota")) / 2)
).select(
    col("imdb_id"),
    col("tmdb_id"),
    col("titulo_principal"),
    col("genero"),
    col("tempo_minutos"),
    col("ano_lancamento"),
    col("popularity"),
    col("media_nota"),
    (col("imdb_votos") + col("tmdb_votos")).alias("total_votos")
)
fato_movies.write.mode("overwrite").parquet("s3://desafio-final-fer/Refined/movies/fato_movies/")


# Carregar dados de séries
series_csv = spark.read.parquet("s3a://desafio-final-fer/Trusted/series_csv/")
series_json = spark.read.parquet("s3a://desafio-final-fer/Trusted/series_json/")

# Filtrar apenas registros que estão presentes em ambos (inner join pelo título principal e ano de lançamento)
series_combined = series_csv.join(
    series_json,
    (series_csv["titulopincipal"] == series_json["name"]) &
    (series_csv["anolancamento"] == series_json["first_air_date"].substr(1, 4)),
    how="inner"
)

# Selecionar e renomear colunas para a camada refined
series_refined = series_combined.select(
    series_csv["id"].alias("imdb_id"),
    series_json["id"].alias("tmdb_id"),
    series_csv["titulopincipal"].alias("titulo_principal"),
    series_csv["titulooriginal"].alias("titulo_original"),
    series_csv["genero"],
    series_csv["tempominutos"].alias("tempo_minutos"),
    series_json["popularity"],
    series_json["genre_ids"],
    series_csv["notamedia"].alias("imdb_nota"),
    series_json["vote_average"].alias("tmdb_nota"),
    series_csv["numerovotos"].alias("imdb_votos"),
    series_json["vote_count"].alias("tmdb_votos"),
    series_csv["anolancamento"].alias("ano_lancamento"),
    series_csv["anotermino"].alias("ano_termino"),
    series_json["first_air_date"],
)

# Salvar dados de séries refinados no S3
# series_refined.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/")

# Dimensão Gênero
dim_genero_series = series_refined.select("genero").distinct()
dim_genero_series.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/dim_genero/")

# Dimensão Tempo
dim_tempo_series = series_refined.select(
    col("ano_lancamento"),
    col("ano_termino"),
    col("first_air_date").alias("data_primeiro_episodio")
).distinct()
dim_tempo_series.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/dim_tempo/")

# Dimensão Duração
dim_duracao_series = series_refined.withColumn(
    "faixa_duracao", when(col("tempo_minutos") < 30, "Curta")
    .when((col("tempo_minutos") >= 30) & (col("tempo_minutos") <= 60), "Média")
    .otherwise("Longa")
).select("faixa_duracao").distinct()
dim_duracao_series.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/dim_duracao/")

# Dimensão Nota
dim_nota_series = series_refined.withColumn(
    "media_nota", ((col("imdb_nota") + col("tmdb_nota")) / 2)
).select(
    col("imdb_id"),
    col("tmdb_id"),
    col("imdb_nota"),
    col("tmdb_nota"),
    col("media_nota"),
    col("imdb_votos"),
    col("tmdb_votos")
).distinct()
dim_nota_series.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/dim_nota/")

# TABELA FATO

# Construir tabela fato consolidando as métricas
fato_series = series_refined.withColumn(
    "media_nota", ((col("imdb_nota") + col("tmdb_nota")) / 2)
).select(
    col("imdb_id"),
    col("tmdb_id"),
    col("titulo_principal"),
    col("genero"),
    col("tempo_minutos"),
    col("ano_lancamento"),
    col("ano_termino"),
    col("popularity"),
    col("media_nota"),
    (col("imdb_votos") + col("tmdb_votos")).alias("total_votos")
)
fato_series.write.mode("overwrite").parquet("s3a://desafio-final-fer/Refined/series/fato_series/")

# Finalizar o trabalho do Glue
job.commit()
