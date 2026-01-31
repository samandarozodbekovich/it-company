from django.contrib import admin

from apps.feedbacks.models.reviews import Review

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user_id', "portfolio_id", "created_at","active"]
    list_filter = ['active', 'created_at']
    search_fields = ['user_id__username', 'portfolio_id__title', 'comment']
    ordering = ['-created_at']
    actions = ['disable_reviews', 'activate_reviews']
    
    def disable_reviews(self, request, queryset):
        queryset.update(active=False)
    
    def activate_reviews(self, request, queryset):
        queryset.update(active=True)