# AWS plan for COREXchange

## Current status

COREXchange is not connected to AWS and is not deployed. This document is a plan for a future hosted version. The AWS services below are recommendations, not services already in use.

## Recommended services

| AWS service | What it would do | When to add it |
| --- | --- | --- |
| **AWS Elastic Beanstalk** | Run the Django web app. The web pages and future REST API can run in the same app. | First hosted version |
| **Amazon RDS for PostgreSQL** | Store accounts, listings, bookings, and other app data. | Before public launch |
| **AWS Secrets Manager** | Store private values such as Django's secret key and the database password. | Before public launch |
| **AWS IAM** | Give the app limited permission to read its secrets and, later, use S3. | When connecting AWS services |
| **Amazon CloudWatch** | Keep app logs and show basic health information. | When the app is hosted |
| **Amazon S3** | Store uploaded listing photos and other user files. | When uploads are built |
| **Amazon SES** | Send account or booking emails. | When email features are built |
| **Amazon Route 53 and AWS Certificate Manager** | Connect a domain name and provide HTTPS. | When using a custom domain |

Elastic Beanstalk runs the Django app on AWS-managed servers. RDS is a separate database. S3 is for uploaded files, not a replacement for the database.

Do not add Redis for the first version unless the app has a real need for background jobs or caching. It would add another service to manage.

## Changes needed before deployment

The current code is not ready to deploy as a public service:

1. Add a dependency list that includes a production web server such as Gunicorn.
2. Update Django settings to use environment-provided production values. The code currently uses SQLite and does not connect to RDS.
3. Add production settings for `DEBUG`, allowed hosts, HTTPS, cookies, and trusted form submissions.
4. Configure static files for production. WhiteNoise can serve the first version's static files; use S3 for user uploads when that feature exists.
5. Add database migrations and check that they can be run safely during deployment.
6. Add health checks and tests for the pages and API routes before exposing them publicly.

The web pages and the future REST API should continue to use the same Django app and service layer.

## Suggested setup order

1. **Finish a small working app locally.** Keep using SQLite while building and testing the first pages and marketplace rules.
2. **Prepare the app for hosting.** Add a production web server, production Django settings, and production static-file handling. These changes are not in the repository yet.
3. **Create an RDS PostgreSQL database.** Keep it private. Allow connections only from the app's network access rules, not from the public internet.
4. **Store private settings safely.** Put the Django secret key and database password in Secrets Manager. Give the app an IAM role that can read only the secrets it needs. Do not put AWS access keys in the source code.
5. **Create an Elastic Beanstalk test environment.** Configure it to use the RDS database, then deploy the app with `DEBUG` turned off. Do not use SQLite on a hosted server for real data.
6. **Set up logs and checks.** Use CloudWatch to review app logs and confirm that the app is healthy.
7. **Add S3 when photo uploads are ready.** Give the app permission to use only its own bucket. Keep the bucket private and serve files safely.
8. **Add a domain and email only when needed.** Use Route 53 and Certificate Manager for a custom HTTPS domain. Use SES for app emails.
9. **Check costs and backups.** AWS services can cost money even during testing. Review current AWS prices, set a budget alert, and enable database backups before launch.

## Important safety notes

- Never commit `.env` files, passwords, secret keys, or AWS access keys.
- Do not make the database or uploaded files public.
- Use an IAM role for the app instead of long-lived AWS access keys.
- Keep a separate test environment from any real-user environment.
- Do not describe the app as deployed on AWS until a real deployment has been completed and tested.
