"""
Profili: ogni utente può avere uno o più profili, di tipo musicista o band.

I dati di accesso stanno in 'accounts.User'; qui c'è quello che si mostra agli altri.
"""

from django.conf import settings
from django.db import models


class Profile(models.Model):
    class ProfileType(models.TextChoices):
        ARTIST = "artist", "Musicista"
        BAND = "band", "Band"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profiles",
        verbose_name="utente",
    )
    profile_type = models.CharField(
        "tipo di profilo",
        max_length=10,
        choices=ProfileType.choices,
        default=ProfileType.ARTIST,
    )
    display_name = models.CharField("nome", max_length=100)
    bio = models.TextField("presentazione", blank=True)
    location = models.CharField("zona", max_length=100, blank=True)
    created_at = models.DateTimeField("creato il", auto_now_add=True)
    updated_at = models.DateTimeField("aggiornato il", auto_now=True)

    class Meta:
        verbose_name = "profilo"
        verbose_name_plural = "profili"
        ordering = ["display_name"]

    def __str__(self):
        return f"{self.display_name} ({self.get_profile_type_display()})"
