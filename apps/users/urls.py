from django.urls import path, reverse_lazy
from django.contrib.auth.views import (
    PasswordChangeView,
    PasswordChangeDoneView,
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView,
)

from .views.signin import CustomLoginView
from .views.signup import signup_view
from .views.home import HomePageView
from .views.user_profile import user_profile_view
from .views.logout import custom_logout_view
from .views.edit_user import ProfileEditView

app_name = 'users'

urlpatterns = [

    # ===== BASIC PAGES =====
    path('', HomePageView.as_view(), name='home'),
    path('signin/', CustomLoginView.as_view(), name='signin'),
    path('signup/', signup_view, name='signup'),
     path(
        'logout/',
        custom_logout_view,
        name='logout'
    ),
    path('profile/', user_profile_view, name='user_profile'),
    path('profile/edit/', ProfileEditView.as_view(), name='edit_user'),

    # ===== PASSWORD CHANGE (LOGIN REQUIRED) =====
    path(
        'password-change/',
        PasswordChangeView.as_view(
            template_name='registration/password_change.html',
            success_url=reverse_lazy('users:password_change_done'),
        ),
        name='password_change'
    ),
    path(
        'password-change/done/',
        PasswordChangeDoneView.as_view(
            template_name='registration/password_change_done.html'
        ),
        name='password_change_done'
    ),

    # ===== PASSWORD RESET (EMAIL FLOW) =====
    path(
        'password-reset/',
        PasswordResetView.as_view(
            template_name='registration/password_reset.html',
            email_template_name='registration/password_reset_email.html',
            success_url=reverse_lazy('users:password_reset_done'),
        ),
        name='password_reset'
    ),
    path(
        'password-reset/done/',
        PasswordResetDoneView.as_view(
            template_name='registration/password_reset_done.html'
        ),
        name='password_reset_done'
    ),
    path(
        'password-reset-confirm/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(
            template_name='registration/password_reset_confirm.html',
            success_url=reverse_lazy('users:password_reset_complete'),
        ),
        name='password_reset_confirm'
    ),
    path(
        'password-reset-complete/',
        PasswordResetCompleteView.as_view(
            template_name='registration/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]
