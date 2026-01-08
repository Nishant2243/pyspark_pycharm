from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("writeData") \
    .getOrCreate()

df = spark.read.option("header", "true").csv(
    "C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.csv"
)

df.coalesce(1) \
  .write \
  .option("header", "true") \
  .mode("overwrite") \
  .csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orderWrite")
