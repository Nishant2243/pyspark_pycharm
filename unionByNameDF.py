import pyspark
print(pyspark.__version__)
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
spark = SparkSession.builder.appName("unionDF").getOrCreate()

orders_schema = StructType([
    StructField("order_id", IntegerType(), True),
    StructField("customer_id", IntegerType(), True),
    StructField("order_date", DateType(), True),
    StructField("status", StringType(), True),
    StructField("amount", DoubleType(), True),
])

data = [
    (1001, 501, None,          "PENDING", 1200.50),
    (1002, None, None,         "PENDING", None),
    (1003, 503, None,          None,      300.00),
    (1004, 504, None,          "CANCELLED", None),
    (1005, 505, None,          "SHIPPED",  999.99),
    (1006, 506, None,          "SHIPPED",  None),
    (1007, None, None,         None,      None),
    (1008, 508, None,          "PENDING",  10.0),
]

newDF=spark.createDataFrame(data, orders_schema)
newDF.show()

orders_schema2 = StructType([
    StructField("order_id", IntegerType(), True),
    StructField("customer_id", IntegerType(), True),
    StructField("order_date", DateType(), True),
    StructField("status", StringType(), True)
 #   StructField("amount", DoubleType(), True),
])


data2 = [
    (2001, 501, None,          "PENDING", 1200.50),
    (2002, None, None,         "PENDING", None),
    (2003, 503, None,          None,      300.00),
    (2004, 504, None,          "CANCELLED", None),
    (2005, 505, None,          "SHIPPED",  999.99),
    (2006, 506, None,          "SHIPPED",  None),
    (1007, None, None,         None,      None),
    (1008, 508, None,          "PENDING",  10.0),
]
#newDF2=spark.createDataFrame(data2, orders_schema2)
#newDF2.show()

data3 = [
    (2001, 501, None,          "PENDING"),
    (2002, None, None,         "PENDING")

]


newDF3=spark.createDataFrame(data3, orders_schema2)
newDF3.show()

unionDF2=newDF.select("order_id","customer_id").unionByName(newDF3.select("order_id","customer_id"))
unionDF2.show()
newDF11=newDF.select("order_id","customer_id")
newDF31=newDF3.select("order_id","customer_id")
unionDF=newDF11.union(newDF31)
unionDF.show()