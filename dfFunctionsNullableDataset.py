from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *

spark=SparkSession.builder.appName("NullableDataset").getOrCreate()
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

filterNullDF=newDF.filter(col("customer_id").isNull())
filterNullDF.show()

filterNotNullDF=newDF.filter(col("customer_id").isNotNull())
filterNotNullDF.show()

#group by operations
groupByDF=newDF.groupBy(col("customer_id")).sum("amount")
groupByDF.show()

groupByDF1=newDF.groupBy("customer_id","order_id").sum("amount")
groupByDF1.show()


groupByDF2=newDF.groupBy(col("customer_id")).agg(sum("amount").alias("order_amt"),
                                                 avg("amount").alias("order_amt_avg"),
                                                 max("amount").alias("order_amt_max"),
                                                 min("amount").alias("order_amt_min"))
groupByDF2.show()