"""
Utente personalizzato: si accede con email e password (niente username).

Qui ci sono SOLO i dati di accesso. Tutto ciò che si mostra agli altri
(strumenti, generi, livello, zona...) andrà nell'app 'profiles',
dopo che avremo deciso il modello account/profilo.
"""

from django.contrib.auth.models import AbstractUser
from django.db import models

from .managers import UserManager


class User(AbstractUser):
    username = None
    email = models.EmailField("email", unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        verbose_name = "utente"
        verbose_name_plural = "utenti"

    def __str__(self):
        return self.email
