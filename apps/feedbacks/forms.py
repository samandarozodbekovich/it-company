from django import forms
from apps.feedbacks.models.contact import Contact
from apps.feedbacks.models.reviews import Review


class ContactForm(forms.ModelForm):
    
    class Meta:
        model = Contact
        fields = ['full_name', 'email', 'phone_number', 'subject', 'message']
        

class ReviewForm(forms.ModelForm):
    
    class Meta:
        model = Review
        fields = ['rating', 'comment']
