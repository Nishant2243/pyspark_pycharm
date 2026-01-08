from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
spark=SparkSession.builder.appName("dataFrameOperations").getOrCreate()

schema = StructType([
    StructField("country", StringType(), nullable=False),
    StructField("capital", StringType(), nullable=False),
    StructField("continent", StringType(), nullable=False),
    StructField("population", LongType(), nullable=False)
])


data = [
    ("India", "New Delhi", "Asia", 1417000000),
    ("United States", "Washington, D.C.", "North America", 339996000),
    ("China", "Beijing", "Asia", 1412000000),
    ("Brazil", "Brasília", "South America", 203100000),
    ("Nigeria", "Abuja", "Africa", 223800000),
    ("United Kingdom", "London", "Europe", 67500000),
    ("France", "Paris", "Europe", 68370000),
    ("Japan", "Tokyo", "Asia", 123900000),
    ("Australia", "Canberra", "Oceania", 26600000),
    ("Canada", "Ottawa", "North America", 39700000),
    ("India", "Bangalore", "Asia", 1417000000)
]



withSchemaDF=spark.createDataFrame(data, schema)
withSchemaDF.show()

filterDF=withSchemaDF.filter(col("country") == "India")
filterDF.show()

filterDF2=withSchemaDF.filter((col("country") == "India") & (col("capital") == "Bangalore" ))
filterDF2.show()

newOrderedDF=withSchemaDF.orderBy(col("population").desc())
newOrderedDF.show()

whereDF=withSchemaDF.where(col("country") == "India")
whereDF.show()



