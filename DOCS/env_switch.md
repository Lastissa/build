# Environment settings

Environment settings let the same code use different values on a developer's computer and on a hosted server. A setting only works when the code reads it.

## Settings used by the current code

`Build/settings.py` loads values from a local `.env` file and reads these names:

| Name | What it is for | Current status |
| --- | --- | --- |
| `SECRET_KEY` | Private key Django uses for security features. | Read by the settings file; keep it private. |
| `DEBUG` | Turns Django's developer details on or off. | Read by the settings file; set to `False` on a public server. |
| `ALLOWED_HOSTS` | Host names that may serve the site. | Read as a comma-separated list; required for startup. |
| `admin_url` | URL path for the Django admin. | Read by the settings file; use `admin/` locally. |

For local development, follow [SETUP.MD](SETUP.MD).

## Settings that are not connected yet

The project currently uses SQLite directly in `Build/settings.py`. It does not read a database URL or connect to AWS.

The names below appeared in an earlier plan, but the code does not currently use them:

- `cloud`
- `serve_frontend`
- `redis_url`
- `database_url`
- `s3_url`

Do not set these expecting them to switch cloud hosting, turn on an API, connect Redis, or connect S3. Those features need code changes first.

See [AWS.MD](../AWS.MD) for the suggested AWS setup and the changes needed before deployment.
