from django.contrib.auth import logout
from django.shortcuts import redirect
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required

# faqat GET va POST bilan ishlashini cheklaymiz
@login_required
@require_http_methods(["GET", "POST"])
def custom_logout_view(request):
    """
    Log out the user and redirect to signin page.
    """
    logout(request)
    return redirect('users:signin')
