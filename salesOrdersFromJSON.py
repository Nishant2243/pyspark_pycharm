from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("SalesOrdersJSON").getOrCreate()

dfSalesJSON=spark.read.option("multiline","true").json("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/sales.json")
dfSalesJSON.show()

dfOrdersJSON=spark.read.option("multiline","true").json("C:/Users/Suman/Desktop/saurav_sql_tutorial/PySparkProject/resources/orders.json")
dfOrdersJSON.show()

joined_df = dfOrdersJSON.join(
    dfSalesJSON,
    ["customer_id", "order_id"],
    "inner"
)
joined_df.show()

