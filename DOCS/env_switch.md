# ENV SWITCH
Important convection that deal with portability with environmenta; variable controls lives here


| Name | Purpose | D-type|
| --- | --- | --- |
| `cloud` | change  between ec2 and **others** |  `bool`|
| `serve_frontend` | Decide if its API only / API + UI| `bool`|
| `redis_url` | Since aws forked redis itself, this is a string| `string`|
| `database_url` | Database | `string`|
| `s3_url` | For keeping objects | `string`|

# AWS SERVICES
The below table highlight the services of AWS used in this project
**NB: THIS MVP SUBSTITUTE IS ONLY FOR MVP AND THE AWS ASPECT HAVE BEEN MADE SURE TO BE TESTED AND ARE WORKING PERFECTLY FOR THIS PROJECT,. PERFECTLY!**


| TYPE| AWS | MVP SUBSTITURE| D-type| WHY |
| --- | --- | --- | --- | --- |
| `server`| --- | --- | --- | --- |
| `cache`| --- | --- | --- | --- |
| `s3`| --- | --- | --- | --- |