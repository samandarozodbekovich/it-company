from django.contrib import admin

from apps.feedbacks.models.contact import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone_number', 'subject', 'created_at')
    search_fields = ('full_name', 'email', 'subject')
    list_filter = ('subject', 'created_at')
    ordering = ('-created_at',)