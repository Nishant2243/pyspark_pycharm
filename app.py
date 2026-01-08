from pyspark.sql import SparkSession

spark= SparkSession.builder.appName("app").master("local[*]").getOrCreate()

df=spark.read.csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.csv")


df.show()
#df.printSchema()