from django.contrib import admin

from apps.company.models.portfolio import Portfolio

@admin.register(Portfolio)
class PortfolioAdmin(admin.ModelAdmin):
    list_display = ("title", "client_name", "project_url")
    search_fields = ("title", "client_name")
    list_filter = ("created_at", "updated_at")