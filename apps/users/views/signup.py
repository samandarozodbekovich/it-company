from django.shortcuts import render, redirect

from apps.users.models.profile import Profile
from ..forms import UserRegistrationForm

def signup_view(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        if user_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            Profile.objects.create(user=user)
            context = {
                'user_form': user_form,
                'user': user,
            }
            return redirect('users:signin')
    else:
        user_form = UserRegistrationForm()
    return render(request, 'registration/signup.html', {'form': user_form})