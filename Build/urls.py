from django.contrib import admin
from django.urls import path
from django.conf import settings


urlpatterns = [
    path(getattr(settings, 'ADMIN_URL' , 'issahabeebemmanuel/'), admin.site.urls, name = "admin"),
]
