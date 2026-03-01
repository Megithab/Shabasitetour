from django.contrib import admin
from .models import Destination


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'region', 'destination_type', 'is_unesco']
    list_filter = ['destination_type', 'is_unesco', 'region']
    search_fields = ['name', 'city', 'description']