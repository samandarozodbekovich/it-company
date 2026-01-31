from django.db import models

from apps.orders.models.order_status import OrderStatus
from apps.services.models.service import Service
from apps.shared.models import BaseTimeModel
from apps.users.models.users import User

class Order(BaseTimeModel):
    user_id = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True
        )
    service_id = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, blank=True
        )
    status_id = models.ForeignKey(
        OrderStatus, on_delete=models.SET_NULL, null=True, blank=True
        )
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    notes = models.TextField(blank=True, null=True)