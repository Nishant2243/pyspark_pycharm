from pyspark.sql import SparkSession
spark=SparkSession.builder.appName("SalesOrdersTXT").getOrCreate()

dfOrdersTXT=spark.read.option("header","true").option("inferSchema","true").option("sep",",").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.txt")
dfOrdersTXT.show()

dfSalesTXT=spark.read.option("header","true").option("inferSchema","true").option("sep",",").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/sales.txt")
dfSalesTXT.show()

inner_join_df = dfOrdersTXT.join(
    dfSalesTXT,
    dfOrdersTXT.order_id == dfSalesTXT.order_id,
    "inner"
)

inner_join_df.show()