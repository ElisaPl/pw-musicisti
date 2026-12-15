from django.contrib import admin

from .models import Ad


@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ("title", "profile", "project_type", "location", "is_active", "created_at")
    list_filter = ("project_type", "is_active")
    search_fields = ("title", "profile__display_name", "location")
    filter_horizontal = ("looking_for_instruments",)
