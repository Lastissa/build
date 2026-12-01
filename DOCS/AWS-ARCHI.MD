# COREXchange: Architecture (AWS MVP)

One project that serves a React web app and a REST API, deployed on AWS for the MVP, with config-driven portability.

## Principles

- The backend is the source of truth. React only displays and sends data.
- The OpenAPI schema is the contract. React types are generated from it.
- Cloud choice is set by env.
- The project runs in two modes: **full** (UI + API) and **API-only**.

## System diagram

```mermaid
flowchart TB
    U["Students (browser)"] --> DNS["Route 53 + ACM<br/>Domain and HTTPS"]
    DNS --> EB

    subgraph EB["Elastic Beanstalk environment"]
        direction LR
        WEB["React web app<br/>Types generated from OpenAPI"] --> API["REST API<br/>Source of truth, OpenAPI spec"]
    end

    API --> RDS[("Amazon RDS<br/>Primary database")]
    API --> S3[("Amazon S3<br/>Uploads and photos")]
    API --> SES["Amazon SES<br/>Account and booking emails"]
    API --> SM["Secrets Manager<br/>DB credentials, keys"]

    EB -.->|"logs and health"| CW["Amazon CloudWatch"]
```

## Components

| AWS service | Role | Why |
| --- | --- | --- |
| Elastic Beanstalk | Runs the app (React build + REST API) on AWS-managed servers | Fastest route to a working MVP |
| Amazon RDS | Primary database, separate from the app server | Durable relational data |
| AWS Secrets Manager | Stores private values (DB credentials, API keys) | Keeps secrets out of the repo and the image |
| Amazon CloudWatch | App logs and basic health information | Needed as soon as the app is hosted |
| Amazon S3 | Uploaded photos and other user files | Storage bucket, not a database replacement |
| Amazon SES | Account and booking emails | Added when email features are built |
| Route 53 + ACM | Custom domain and HTTPS | Production-ready URL |

## Request flows

1. **Page load (full mode):** browser → Route 53 / ACM (HTTPS) → Beanstalk → React build served by the app.
2. **API call:** React → REST API → RDS. The API validates, applies rules and returns JSON that matches the OpenAPI schema.
3. **Photo upload:** the client asks the API for a presigned S3 URL, then uploads directly to S3. The API stores only the object key.
4. **Email:** API → SES (e.g. booking confirmation).
5. **Secrets:** the API reads credentials from Secrets Manager at startup, never from committed files.

## Run modes

| Mode | What runs | Use |
| --- | --- | --- |
| Full | React build + REST API | Normal deployment |
| API-only | REST API only (UI disabled by env flag) | Mobile clients, third-party consumers, separate frontend hosting |

## Portability rules (keep them cheap)

- Ship a `Dockerfile`; do not depend on Beanstalk-only features.
- All config comes from env variables (`CLOUD_PROVIDER`, DB URL, bucket name, mail settings).
- Put storage, email and secrets behind small adapter interfaces (`StorageAdapter`, `MailAdapter`, `SecretsAdapter`). AWS is the first implementation.
- Full multi-cloud support is out of scope for the MVP. The adapters just keep the door open.

## Known gaps and risks

- **Payments are missing.** A rental marketplace needs deposits or escrow (Paystack or Flutterwave). Without it, a lost or damaged item breaks trust in the platform.
- **SES sandbox.** New accounts can only email verified addresses until production access is requested. Request it before launch.
- **Cost.** RDS and any load balancer are the likely cost drivers. Use a single-instance Beanstalk environment for the MVP. Verify current AWS free-tier and credit terms yourself before assuming anything is free.
- **Route 53.** A hosted zone has a monthly charge. The domain can be registered elsewhere and pointed at AWS nameservers.
- **Direct S3 uploads.** Routing photos through the API wastes a small instance; use presigned URLs.

## MVP feature checklist

- [ ] Authentication and authorization
- [ ] Listings (skills and rentable items)
- [ ] Bookings
- [ ] Payments and deposits
- [ ] Photo uploads (S3)
- [ ] Transactional emails (SES)

## Next steps

1. Write the OpenAPI spec for auth and listings first; generate React types from it.
2. Define the data model: users, listings, bookings, payments.
3. Add the storage, mail and secrets adapters.
4. Containerise the app and deploy a single-instance Beanstalk environment.
5. Request SES production access and set up the domain and HTTPS.