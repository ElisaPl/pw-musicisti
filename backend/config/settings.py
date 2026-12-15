"""
Impostazioni del progetto.

Tutto quello che cambia tra un computer e l'altro (password, host, debug...)
si legge dalle variabili d'ambiente: vedi il file .env.example nella cartella principale.
Custode di questo file: infrastruttura.
"""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def env(name, default=None):
    return os.environ.get(name, default)


def env_bool(name, default=False):
    return env(name, str(default)).lower() in ("1", "true", "yes", "on")


def env_list(name, default=""):
    return [item.strip() for item in env(name, default).split(",") if item.strip()]


# --- Nome dell'app -----------------------------------------------------------
# Unico punto del back-end in cui compare il nome dell'app.
# Quando avremo il nome definitivo basta cambiare APP_NAME nel file .env.
APP_NAME = env("APP_NAME", "App Musicisti")

# --- Sicurezza ---------------------------------------------------------------
SECRET_KEY = env("DJANGO_SECRET_KEY", "solo-per-sviluppo-cambiami")
DEBUG = env_bool("DJANGO_DEBUG", True)
ALLOWED_HOSTS = env_list("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,backend")

# --- App installate ----------------------------------------------------------
INSTALLED_APPS = [
    "daphne",  # server ASGI: serve sia HTTP sia WebSocket (chat)
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # librerie esterne
    "rest_framework",
    "drf_spectacular",
    "corsheaders",
    "channels",
    # le nostre app: una per area di lavoro
    "accounts",  # area 1 - account e login
    "profiles",  # area 1 - profili musicista / band
    "ads",  # area 2 - annunci
    "search",  # area 3 - ricerca e home
    "chat",  # area 4 - chat
    "notifications",  # area 4 - notifiche
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# --- Database ----------------------------------------------------------------
# Con Docker si usa PostgreSQL. Senza POSTGRES_HOST (es. test veloci senza Docker)
# si ripiega su SQLite: comodo, ma il riferimento resta PostgreSQL.
if env("POSTGRES_HOST"):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "HOST": env("POSTGRES_HOST"),
            "PORT": env("POSTGRES_PORT", "5432"),
            "NAME": env("POSTGRES_DB", "app"),
            "USER": env("POSTGRES_USER", "app"),
            "PASSWORD": env("POSTGRES_PASSWORD", "app"),
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

# --- Utente personalizzato ---------------------------------------------------
# Va definito PRIMA della prima migrazione: cambiarlo dopo è molto doloroso.
AUTH_USER_MODEL = "accounts.User"

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# --- Lingua e fuso orario ----------------------------------------------------
LANGUAGE_CODE = "it"
TIME_ZONE = "Europe/Rome"
USE_I18N = True
USE_TZ = True

# --- File statici e caricati -------------------------------------------------
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# --- API REST ----------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
}

# Documentazione automatica delle API: /api/docs/
SPECTACULAR_SETTINGS = {
    "TITLE": f"{APP_NAME} API",
    "DESCRIPTION": "API del project work. Ogni area documenta qui i suoi endpoint.",
    "VERSION": "0.1.0",
}

# --- CORS / CSRF (front-end su un'altra porta in sviluppo) ---------------------
CORS_ALLOWED_ORIGINS = env_list("CORS_ALLOWED_ORIGINS", "http://localhost:5173")
CORS_ALLOW_CREDENTIALS = True
CSRF_TRUSTED_ORIGINS = env_list("CSRF_TRUSTED_ORIGINS", "http://localhost:5173")

# --- Channels (WebSocket per chat e notifiche) ---------------------------------
# Con Redis disponibile si usa Redis; altrimenti un canale in memoria (solo sviluppo/test).
if env("REDIS_URL"):
    CHANNEL_LAYERS = {
        "default": {
            "BACKEND": "channels_redis.core.RedisChannelLayer",
            "CONFIG": {"hosts": [env("REDIS_URL")]},
        }
    }
else:
    CHANNEL_LAYERS = {"default": {"BACKEND": "channels.layers.InMemoryChannelLayer"}}
