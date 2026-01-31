from django import forms

from apps.users.models.profile import Profile
from .models import User  

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'full_name', 'phone_number']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data


class UserEditForm(forms.ModelForm):
    
    class Meta:
        model = User
        fields = ['full_name', 'email', 'username', 'phone_number']
    
        
class ProfileEditForm(forms.ModelForm):
    
    class Meta:
        model = Profile
        fields = ['photo', 'birth_date']
        
