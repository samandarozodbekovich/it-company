from django.contrib import admin

from apps.services.models.service import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['id', 'category', 'name', 'description']
    list_filter = ['category',]