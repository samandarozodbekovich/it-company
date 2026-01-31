from django.contrib import admin

from apps.orders.models.order import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["id", "user_id", "service_id", "status_id", "total_price"]
    list_filter = ["user_id", "service_id", "status_id"]
    search_fields = ['total_price', "notes"]