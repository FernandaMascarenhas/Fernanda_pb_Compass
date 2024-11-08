import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.dynamicframe import DynamicFrame
import re
from pyspark.sql import functions as SqlFuncs

args = getResolvedOptions(sys.argv, ['JOB_NAME'])
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# Script generated for node Amazon S3
AmazonS3_node1730986304911 = glueContext.create_dynamic_frame.from_options(
    format_options={"quoteChar": "\"", "withHeader": True, "separator": "|"}, 
    connection_type="s3", 
    format="csv", 
    connection_options={"paths": ["s3://desafio-final-fer/Raw/Local/CSV/Series/2024/10/24/"], "recurse": True}, 
    transformation_ctx="AmazonS3_node1730986304911"
)

# Script generated for node Change Schema
ChangeSchema_node1730986375810 = ApplyMapping.apply(
    frame=AmazonS3_node1730986304911, 
    mappings=[
        ("id", "string", "id", "string"), 
        ("tituloPincipal", "string", "tituloPincipal", "string"), 
        ("tituloOriginal", "string", "tituloOriginal", "string"), 
        ("anoLancamento", "string", "anoLancamento", "int"), 
        ("anoTermino", "string", "anoTermino", "int"), 
        ("tempoMinutos", "string", "tempoMinutos", "float"), 
        ("genero", "string", "genero", "string"), 
        ("notaMedia", "string", "notaMedia", "float"), 
        ("numeroVotos", "string", "numeroVotos", "int")
    ], 
    transformation_ctx="ChangeSchema_node1730986375810"
)

# Script generated for node Filter
Filter_node1730986490037 = Filter.apply(
    frame=ChangeSchema_node1730986375810, 
    f=lambda row: (
        row["genero"] == "Drama,Romance" and 
        row["anoLancamento"] is not None and 
        row["tempoMinutos"] is not None
    ), 
    transformation_ctx="Filter_node1730986490037"
)

# Script generated for node Drop Duplicates
DropDuplicates_node1730987121586 = DynamicFrame.fromDF(
    Filter_node1730986490037.toDF().dropDuplicates(["id"]), 
    glueContext, 
    "DropDuplicates_node1730987121586"
)

# Script generated for node Amazon S3
AmazonS3_node1730986550839 = glueContext.write_dynamic_frame.from_options(
    frame=DropDuplicates_node1730987121586, 
    connection_type="s3", 
    format="glueparquet", 
    connection_options={"path": "s3://desafio-final-fer/Trusted/series_csv/", "partitionKeys": []}, 
    format_options={"compression": "snappy"}, 
    transformation_ctx="AmazonS3_node1730986550839"
)

job.commit()
