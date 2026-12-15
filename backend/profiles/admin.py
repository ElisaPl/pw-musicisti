from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "profile_type", "user", "location", "created_at")
    list_filter = ("profile_type",)
    search_fields = ("display_name", "user__email", "location")
