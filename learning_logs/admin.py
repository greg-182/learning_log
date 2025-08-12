from django.contrib import admin

from .models import Topic, Entry  # . look for in the same directory

# Register your models here.
admin.site.register(Topic)
admin.site.register(Entry)
