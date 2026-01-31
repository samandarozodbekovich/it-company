
from apps.users.models.profile import Profile
from django.contrib import admin


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user__username', 'birth_date')
    search_fields = ('user__username',)