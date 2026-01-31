
from django.db import models

from apps.services.models.service_category import ServiceCategory
from apps.shared.models import BaseTimeModel

class Service(BaseTimeModel):
    category = models.ForeignKey(ServiceCategory, on_delete=models.SET_NULL, null=True, related_name='services')
    name = models.CharField(max_length=255)
    description =  models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    