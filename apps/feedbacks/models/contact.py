from django.db import models

from apps.shared.models import BaseTimeModel


class Contact(BaseTimeModel):
    full_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=254)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    
    def __str__(self):
        return self.email