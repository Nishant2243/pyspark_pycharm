from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.functions import lit
from pyspark.sql.types import *



sparkPractice=SparkSession.builder.appName("practiceDFOperations").getOrCreate()

schema = StructType([

    StructField("customer_name", StringType(), nullable=False),
    StructField("customer_address", StringType(), nullable=False),
    StructField("customer_phone", StringType(), nullable=False),
    StructField("customer_email", StringType(), nullable=False),
    StructField("amount", LongType(), nullable=False)
])

data=[
    ("John", "USA","123456789","john@gmail.com",1000),
    ("Betel", "Canada","0123456789","betel@gmail.com",10000)
]

#withSchemaDFpractice=spark.createDataFrame(data, schema)
#withSchemaDFpractice.show()

#emptyDFpractice=spark.createDataFrame([], schema)
#emptyDFpractice.show()

#dfOrdersTXTPractice=sparkPractice.read.option("header","true").option("inferSchema","true").option("sep",",").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.txt")

#dfOrdersTXTPractice.show()

#add

#addedColumnDFOrdersTXTPractice=dfOrdersTXTPractice.withColumn("Age",lit(20))
#addedColumnDFOrdersTXTPractice.show()

#rename
#renamedColumnDFOrdersTXTPractice=addedColumnDFOrdersTXTPractice.withColumnRenamed("Age","NewAge")
#renamedColumnDFOrdersTXTPractice.show()

data1=[
    ("John", "USA","123456789","john@gmail.com",1000),
    ("Betel", "Canada","0123456789","betel@gmail.com",10000)
]

seqDF=sparkPractice.createDataFrame(data1,["customer_name","customer_address","customer_phone","customer_email","amount"])
seqDF.show()

rdd1=sparkPractice.sparkContext.parallelize(data)
newDFFromRDD=rdd1.toDF(["customer_name","customer_address","customer_phone","customer_email","amount"])
newDFFromRDD.show()

