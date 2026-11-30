# Development plan

This is an order of work, not a deadline. Build and test one small part at a time.

1. **Build the first web pages.** Use Django templates for the main campus marketplace screens.
2. **Add the data and business rules.** Create the models and shared services for listings, bookings, and rentals.
3. **Test the main web flows.** Make sure a student can use the important pages safely and clearly.
4. **Add the REST API.** Make API routes call the same services used by the web pages, so future mobile apps use the same rules.
5. **Prepare for hosting.** Add production settings, choose a managed database, and then follow the AWS plan.

See [ARCHI.MD](ARCHI.MD) for how the web pages and API should share the backend.
