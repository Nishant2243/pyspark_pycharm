from  pyspark.sql import SparkSession
spark = SparkSession.builder.appName("dataWithoutHeader").getOrCreate()

df=spark.read.option("header","true").option("inferSchema","true").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.csv")

df.show(1)