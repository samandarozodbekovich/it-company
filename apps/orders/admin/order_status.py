from django.contrib import admin

from apps.orders.models.order_status import OrderStatus

@admin.register(OrderStatus)
class OrderStatusAdmin(admin.ModelAdmin):
    list_display = ['id', "name"]