from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from apps.company.models.portfolio import Portfolio
from apps.services.models.service import Service
from apps.shared.models import BaseTimeModel
from apps.users.models.users import User



class Review(BaseTimeModel):
    user = models.ForeignKey(User, on_delete=models.SET_NULL,
                                null=True, blank=True, related_name='reviews')
    portfolio = models.ForeignKey(Portfolio, on_delete=models.SET_NULL,
                                     null=True, blank=True, related_name='reviews')
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        blank=True, null=True
    )
    comment = models.TextField(blank=True, null=True)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Review by {self.user} for {self.portfolio}"
    