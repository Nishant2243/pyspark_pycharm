from pyspark.sql import SparkSession
from pyspark.sql.functions import lit
from pyspark.sql.types import *
spark=SparkSession.builder.appName("dataFrameOperations").getOrCreate()
rdd=spark.sparkContext.parallelize([
    ("India", "New Delhi", "Asia", 1417000000),
    ("United States", "Washington, D.C.", "North America", 339996000),
    ("China", "Beijing", "Asia", 1412000000)
])

newDF=rdd.toDF(["country", "capital", "continent", "population"])
newDF.show()

emptyRDD=spark.sparkContext.emptyRDD()
schema = StructType([
    StructField("country", StringType(), nullable=False),
    StructField("capital", StringType(), nullable=False),
    StructField("continent", StringType(), nullable=False),
    StructField("population", LongType(), nullable=False)
])
emptyDF=spark.createDataFrame(emptyRDD, schema)
emptyDF.show()
