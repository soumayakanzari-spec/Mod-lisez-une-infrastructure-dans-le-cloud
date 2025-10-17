import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, expr
from pyspark.sql.types import StructType, StringType, IntegerType

# Configuration de l’environnement Python
os.environ['PYSPARK_PYTHON'] = 'python'
os.environ['PYSPARK_DRIVER_PYTHON'] = 'python'



# os.environ : indique à PySpark d’utiliser python (utile en environnement Windows pour éviter certains bugs).

#On importe PySpark SQL, les fonctions pour parser du JSON, et définir un schéma de données.`


# Création de la SparkSession
#Ajoute le connecteur Kafka compatible avec Spark 3.5.0 et Scala 2.12
spark = SparkSession.builder \
    .appName("KafkaTicketProcessor") \
    .config("spark.jars.packages", "org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.0") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")  # Reduce log verbosity

schema = StructType() \
    .add("ticket_id", StringType()) \
    .add("client_id", IntegerType()) \
    .add("created_at", StringType()) \
    .add("request", StringType()) \
    .add("type", StringType()) \
    .add("priority", StringType())


#Lecture du stream Kafka
df_kafka = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "redpanda:9092") \
    .option("subscribe", "client_tickets") \
    .option("group.id", "spark-ticket-processor") \
    .option("startingOffsets", "earliest") \
    .load()

# Parsing du JSON
#DataFrame df_parsed contenant les données JSON de Kafka transformées en colonnes Spark structurées, 

df_parsed = df_kafka.selectExpr("CAST(value AS STRING) as json_str") \
    .select(from_json(col("json_str"), schema).alias("data")) \
    .select("data.*")

# Count by type (your original aggregation)
#
df_counts = df_parsed.groupBy("type").count()


#Écriture en streaming vers la console
query = df_counts.writeStream \
    .outputMode("complete") \
    .format("console") \
    .option("truncate", "false") \
    .option("checkpointLocation", "/tmp/checkpoints/ticket_counts")\
    .start()

#Affiche les résultats en continu dans la console
#Utilise un répertoire de checkpoint (obligatoire en streaming pour la tolérance aux pannes)

query.awaitTermination()