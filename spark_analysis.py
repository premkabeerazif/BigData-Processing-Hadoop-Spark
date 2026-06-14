from pyspark.sql import SparkSession
from pyspark.sql.functions import col

# Create Spark session
spark = SparkSession.builder \
    .appName("Amazon Review Analysis") \
    .getOrCreate()

# Read JSON dataset from HDFS
df = spark.read.json("hdfs://localhost:9000/input/reviews_Electronics_5.json.gz")

# Show schema
df.printSchema()

# Select overall ratings
ratings = df.select("overall")

# Count reviews by rating
rating_counts = ratings.groupBy("overall").count().orderBy("overall")

# Show results
rating_counts.show()

# Save output
rating_counts.write.mode("overwrite").csv("hdfs://localhost:9000/spark_output")

# Stop Spark
spark.stop()
