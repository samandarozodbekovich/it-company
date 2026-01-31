    
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404
from apps.users.models import User
from apps.users.models.profile import Profile

@login_required
def user_profile_view(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    context = {
        'user': user,
        'profile': profile,
    }
    return render(request, 'pages/user_profile.html', context)