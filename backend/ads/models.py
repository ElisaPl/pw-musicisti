"""
Annunci: una richiesta pubblicata da un profilo per cercare un musicista o una band.
"""

from django.db import models


class Ad(models.Model):
    class ProjectType(models.TextChoices):
        STABLE = "stable", "Progetto stabile"
        COLLABORATION = "collaboration", "Collaborazione / turnista"
        EVENT = "event", "Evento"
        OTHER = "other", "Altro"

    profile = models.ForeignKey(
        "profiles.Profile",
        on_delete=models.CASCADE,
        related_name="ads",
        verbose_name="profilo",
    )
    title = models.CharField("titolo", max_length=200)
    description = models.TextField("descrizione")
    project_type = models.CharField(
        "tipo di progetto",
        max_length=20,
        choices=ProjectType.choices,
        default=ProjectType.COLLABORATION,
    )
    location = models.CharField("zona", max_length=100, blank=True)
    looking_for_instruments = models.ManyToManyField(
        "profiles.Instrument",
        related_name="ads",
        blank=True,
        verbose_name="strumenti cercati",
    )
    is_active = models.BooleanField("attivo", default=True)
    created_at = models.DateTimeField("creato il", auto_now_add=True)
    updated_at = models.DateTimeField("aggiornato il", auto_now=True)

    class Meta:
        verbose_name = "annuncio"
        verbose_name_plural = "annunci"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
