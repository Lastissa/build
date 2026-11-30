# COREXchange

COREXchange is a planned campus marketplace where students can offer services and rent items from one another.

Students can use skills they already have to earn money. Other students can get help or borrow items without having to buy everything themselves.

## The idea

COREXchange brings two campus needs together:

- **Services:** students find and offer skills, such as tutoring or design.
- **Rentals:** students list items that other students can borrow for a set time.

The product is being designed with trust in mind. Possible safety features include student verification, clear rental handovers, transaction-based reviews, and a way to handle disputes. These features are planned; they are not implemented yet.

## How it is being built

The first goal is a web app made with Django templates. Django will handle the pages and the business rules. A REST API is planned for later so a mobile app can use the same backend and data.

The web pages and the future API should use the same service layer. This keeps the main rules in one place instead of building separate systems for web and mobile.

## Current status

This project is at an early stage. The repository currently contains a basic Django project. The marketplace pages, service and rental flows, database models, and REST endpoints are not in place yet.

AWS has not been set up for this project. The AWS document describes a possible setup; it does not mean the app is deployed or using AWS today.

## AWS plan

The proposed hosting path is AWS Elastic Beanstalk for the Django app and Amazon RDS for the production database. AWS is not connected yet. See the [AWS plan](AWS.MD) for the suggested services and steps.

## Project documents

- [Local setup and current project notes](DOCS/SETUP.MD)
- [Architecture plan](DOCS/ARCHI.MD)
- [AWS services and deployment plan](AWS.MD)
- [Internal documentation index](DOCS/INTERNAL.MD)
