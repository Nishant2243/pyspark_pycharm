from pyspark.sql import SparkSession

spark=SparkSession.builder.appName("salesOrder").getOrCreate()

dfOrders=spark.read.option("header","true").option("inferSchema","true").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.csv")
dfOrders.show()


dfSales=spark.read.option("header","true").option("inferSchema","true").csv("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/sales.csv")
dfSales.show()

inner_join_df = dfOrders.join(
    dfSales,
    dfOrders.order_id == dfSales.order_id,
    "inner"
)

inner_join_df.show()
