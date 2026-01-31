from django.db import models

from apps.shared.models import BaseTimeModel

class TeamMember(BaseTimeModel):
    full_name = models.CharField(max_length=255)
    position = models.CharField(max_length=255, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='team_photos/', blank=True, null=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.full_name
    