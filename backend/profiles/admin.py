from django.contrib import admin

from .models import Genre, Instrument, Profile


@admin.register(Instrument)
class InstrumentAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name", "parent")
    list_filter = ("parent",)
    search_fields = ("name",)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("display_name", "profile_type", "user", "location", "created_at")
    list_filter = ("profile_type",)
    search_fields = ("display_name", "user__email", "location")
    filter_horizontal = ("instruments",)
