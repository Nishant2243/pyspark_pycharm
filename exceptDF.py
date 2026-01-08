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

newDF2=spark.createDataFrame(data2, orders_schema)
newDF2.show()

exceptDF=newDF.exceptAll(newDF2)
exceptDF.show()


exceptDF2=newDF2.exceptAll(newDF)
exceptDF2.show()