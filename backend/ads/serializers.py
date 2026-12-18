from rest_framework import serializers

from .models import Ad

__all__ = ["AdSerializer"]


class AdSerializer(serializers.ModelSerializer):
    profile_name = serializers.CharField(source="profile.display_name", read_only=True)
    looking_for_instrument_names = serializers.StringRelatedField(
        source="looking_for_instruments",
        many=True,
        read_only=True,
    )
    
    class Meta:
        model = Ad
        fields = [
            "id",
            "profile",
            "profile_name",
            "title",
            "description",
            "project_type",
            "location",
            "looking_for_instruments",
            "looking_for_instrument_names",
            "is_active",
        ]