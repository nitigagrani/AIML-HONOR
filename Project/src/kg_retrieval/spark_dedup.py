def run_spark_dedup(input_path,output_path):
    # Optional Spark job. Requires Java and PySpark; core dashboard does not import it.
    try:
        from pyspark.sql import SparkSession,functions as F
    except ImportError as exc:
        raise RuntimeError("Install optional PySpark with: pip install pyspark") from exc
    spark=SparkSession.builder.appName("EnterpriseKGDedup").getOrCreate()
    try:
        df=spark.read.text(input_path).withColumnRenamed("value","text")
        normalized=df.withColumn("normalized",F.lower(F.regexp_replace("text",r"\\W+"," ")))
        dedup=normalized.dropDuplicates(["normalized"])
        dedup.write.mode("overwrite").parquet(output_path)
        return dedup.count()
    finally:spark.stop()
