"""
URL principali. Ogni app ha il suo file urls.py e qui viene solo "agganciata".
Custode: infrastruttura. Le aree modificano solo il proprio <app>/urls.py.
"""

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

from .views import health

urlpatterns = [
    path("admin/", admin.site.urls),
    # controllo rapido che il back-end risponda
    path("api/health/", health, name="health"),
    # documentazione automatica delle API
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path("api/docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
    # un prefisso per ogni area
    path("api/accounts/", include("accounts.urls")),
    path("api/profiles/", include("profiles.urls")),
    path("api/ads/", include("ads.urls")),
    path("api/search/", include("search.urls")),
    path("api/chat/", include("chat.urls")),
    path("api/notifications/", include("notifications.urls")),
]
