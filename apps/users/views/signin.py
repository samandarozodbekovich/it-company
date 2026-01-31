from django.contrib.auth.views import LoginView


class CustomLoginView(LoginView):
    template_name = 'registration/signin.html'
    redirect_authenticated_user = True
    