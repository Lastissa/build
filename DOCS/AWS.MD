# AWS Service for COREXchange


## services

| AWS service | Purpose | Motive |
| --- | --- | --- |
| **AWS Elastic Beanstalk** | Aplication Server| Faster MVP|
| **Amazon RDS** | Database | Primary Database |
| **AWS Secrets Manager** | Store private values | Primary |
| **Amazon CloudWatch** | Keep app logs and show basic health information. | When the app is hosted |
| **Amazon S3** | Store uploaded photos & other user files. | Storage Bucket |
| **Amazon SES** | Send account or booking emails. | When email features are built |
| **Amazon Route 53 and AWS Certificate Manager** | Connect a domain name & provide HTTPS. | Custom Domain |

Elastic Beanstalk runs the platform app on AWS-managed servers. RDS is a separate database. S3 is for uploaded files and not a replacement for the database.