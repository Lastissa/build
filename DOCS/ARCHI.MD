# COREXchange architecture

## Status

This is the planned design. The current repository is a basic Django project. The marketplace pages, business rules, database models, and API are not implemented yet.

## One backend for web and mobile

The first product will be a web app built with Django templates. A REST API is planned for a future mobile app.

Both ways of using the product should rely on the same backend and database:

1. A student opens a page or sends an API request.
2. A small Django view checks the request and passes the work to a service.
3. The service applies the marketplace rules.
4. Django reads or updates the database.
5. The view returns a web page or an API response.

The service layer is the shared source for business rules. The web page and API should not create separate versions of those rules.

## Keep views small

- **Views** receive requests and return pages or API responses.
- **Services** handle actions such as creating a listing or placing a booking.
- **Models** describe the data stored in the database.
- **Templates** display pages for the web app.
- **Serializers** will turn data into and out of the REST API when it is added.

Keep the first version simple. Add a new app or service when there is a real feature to put there.

## Current files

- `Build/settings.py` contains Django settings. It currently uses SQLite and reads some values from environment variables.
- `Build/urls.py` currently routes to the Django admin only.
- `manage.py` starts Django management commands.

There are no marketplace apps, templates, service modules, or API routes in the repository yet.

## Planned growth

1. Build the web pages with Django templates.
2. Add the marketplace data models and shared services.
3. Add REST endpoints that call those same services.
4. Move from local SQLite to a managed database before public deployment.
5. Add cloud storage and other AWS services only when the product needs them.

See [AWS.MD](../AWS.MD) for the proposed AWS setup.
