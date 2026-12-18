"""Endpoint dell'app 'ads'. Montati sotto /api/ads/ (vedi config/urls.py)."""

from rest_framework.routers import SimpleRouter

from .views import AdViewSet

app_name = "ads"

router = SimpleRouter()
router.register(r"", AdViewSet, basename="ads")

urlpatterns = router.urls