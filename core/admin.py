

# Register your models here.
from django.contrib import admin

# Change site header, title, and index title
admin.site.site_header = "Nimap Administration"      # Top header
admin.site.site_title = "Nimap Admin Portal"         # Browser tab title
admin.site.index_title = "Welcome to Nimap Admin"   # Index page title

from django.contrib import admin
from .models import Client, Project

admin.site.register(Client)
admin.site.register(Project)
