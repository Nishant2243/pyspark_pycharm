
from pyspark.sql import SparkSession
from pyspark.sql.functions import lit
spark=SparkSession.builder.appName("dataFrameOperations").getOrCreate()

dfOrdersTXT=spark.read.option("header","true").option("inferSchema","true").option("sep",",").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.txt")
dfOrdersTXT.show()
#add column
newOrderDF=dfOrdersTXT.withColumn("Age",lit(20))
newOrderDF.show()

#rename column
RenamedOrderDF=newOrderDF.withColumnRenamed("Age","RenamedAge")
RenamedOrderDF.show()

data = [("Alice", 25), ("Bob", 30)]
sequenceDF=spark.createDataFrame(data, ["Name", "Age"])
sequenceDF.show()