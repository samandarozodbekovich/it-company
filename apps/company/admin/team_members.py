from django.contrib import admin

from apps.company.models.team_members import TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'position', 'email',)
    search_fields = ('full_name', 'position', 'email',)
    list_filter = ('is_active',)