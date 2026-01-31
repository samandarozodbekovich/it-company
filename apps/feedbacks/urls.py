from django.urls import path

from apps.feedbacks.views.contact import ContactPageView
from apps.feedbacks.views.reviews import ReviewDeleteView

app_name = 'feedbacks'

urlpatterns = [
    path('contact/', ContactPageView.as_view(), name='contact'),
    path('reviews/delete/<int:pk>/', ReviewDeleteView.as_view(), name='review_delete'),
]