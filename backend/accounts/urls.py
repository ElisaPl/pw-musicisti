"""Endpoint dell'app 'accounts'. Montati sotto /api/accounts/ (vedi config/urls.py)."""

from django.urls import path

from . import views

urlpatterns = [
    path("me/", views.me, name="accounts-me"),
]
