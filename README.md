# Spotify End-To-End Data-Engineering-Project
## Introduction
In this project we will build an ETL(Extract, Transform, Load) pipeline using the spotify API on aws. The pipeline will retrieve data from the spotify API, transform it to a desired format and load it to an AWS data store.

### Dataset Used/ API
This API contains information about music artist, albums and songs

### Services USed
1. **S3 (Simple Storage Service):** Amazon S3 (Simple Storage Service) is a highly scalable object storage service that can store and retrieve any amount of data from anywhere on the web. It is commonly used to store and distribute large media files , data backups and static website files.

2. **AWS Lambda:** AWS lambda is a serverless computing service that lets you run your code without managing servers . You can use lambda to run code in response to events like changes in S3 , DynamoDb or other AWS services.

3. ** Cloudwatch: ** Aws cloudwatch is a monitoring service for AWS resources and the applications you run on them. You can use cloudwatch to collect and track metrics , collect and monitor log files, and set alarms.

4. ** AWS Glue: ** An AWS Glue Crawler is a service in AWS Glue that connects to your data store, scans the data, and automatically infers its schema (structure). It then creates or updates table definitions in the AWS Glue Data Catalog so that the data can be queried with Athena, Redshift Spectrum, or Spark jobs.

5. ** Data Catalog: ** AWS Glue Data Catalog = “metadata database” that makes raw data in S3 (and other sources) queryable & organized.

6. ** Amazon Athena: ** Amazon Athena is a serverless, interactive query service that lets you run SQL queries directly on data stored in Amazon S3.

   ### Install Packages
   ```
   pip install pandas
   pip install numpy
   pip install spotipy
   ```

   ### Project Execution Flow
   Extract data from API -> Lambda Trigger (Every one hour) -> Run Extract Code -> Store Raw data -> Trigger Transform function -> Transform data and load it -> Query using Athena

   
