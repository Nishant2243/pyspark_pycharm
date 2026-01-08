from pyspark.sql import SparkSession
spark= (
    SparkSession.builder
    .appName("writeData")
    .config("spark.hadoop.io.native.lib.available", "false")
    .config("spark.hadoop.io.nativeio.enabled", "false")
    .config("spark.hadoop.mapreduce.fileoutputcommitter.algorithm.version", "1")
    .config("spark.hadoop.fs.file.impl", "org.apache.hadoop.fs.LocalFileSystem")
    .config("spark.hadoop.fs.file.impl.disable.cache", "true")
    .getOrCreate()
)
df=spark.read.option("inferSchema","true").option("header","true").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.csv")

df.show(1)

df.write.option("header","true").option("delimiter",",").mode("overwrite").csv("file:///C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orderWrite")