from django.conf import settings
from drf_spectacular.utils import extend_schema, inline_serializer
from rest_framework import serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response


@extend_schema(
    summary="Controlla che il back-end sia attivo",
    responses=inline_serializer(
        "Health", fields={"status": serializers.CharField(), "app": serializers.CharField()}
    ),
)
@api_view(["GET"])
@permission_classes([AllowAny])
def health(request):
    return Response({"status": "ok", "app": settings.APP_NAME})
