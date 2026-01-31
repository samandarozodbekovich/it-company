
from django.db import models

from apps.services.models.service import Service
from apps.shared.models import BaseTimeModel

class Portfolio(BaseTimeModel):
    service_id = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='portfolios')
    title = models.CharField(max_length=255)
    description = models.TextField()
    client_name = models.CharField(max_length=255)
    project_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.title