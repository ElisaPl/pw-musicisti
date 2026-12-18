from rest_framework import viewsets

from .models import Ad
from .serializers import AdSerializer

__all__ = [
    "AdViewSet",
]


class AdViewSet(viewsets.ModelViewSet):
    queryset = Ad.objects.filter(is_active=True)
    serializer_class = AdSerializer