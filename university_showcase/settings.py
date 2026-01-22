"""
Django settings for university_showcase project.
"""

from pathlib import Path
import os
from dotenv import load_dotenv

import dj_database_url

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


# ---------- helpers ----------
def env_bool(name: str, default: bool = False) -> bool:
    val = os.getenv(name)
    if val is None:
        return default
    return val.strip().lower() in ("1", "true", "yes", "y", "on")


# ---------- core ----------
SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "django-insecure-x9x4a8!7ov$je83*@a-5#$dbqlhx-prvdj&1a05z84*w&e=6_m",
)

DEBUG = env_bool("DEBUG", True)

# Render автоматически прокидывает RENDER_EXTERNAL_HOSTNAME
RENDER_HOST = os.getenv("RENDER_EXTERNAL_HOSTNAME", "").strip()

RENDER_HOST = os.getenv("RENDER_EXTERNAL_HOSTNAME", "").strip()

if DEBUG:
    ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
else:
    ALLOWED_HOSTS = [RENDER_HOST, "university-showcase.onrender.com"]

CSRF_TRUSTED_ORIGINS = []
if not DEBUG and RENDER_HOST:
    CSRF_TRUSTED_ORIGINS = [f"https://{RENDER_HOST}"]


INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "projects",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",  # статика на Render
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "university_showcase.urls"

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

WSGI_APPLICATION = "university_showcase.wsgi.application"


# ---------- database ----------
# На Render будет DATABASE_URL (postgres://...)
# Локально можно жить на sqlite, если DATABASE_URL не задан
DATABASES = {
    "default": dj_database_url.config(
        default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}",
        conn_max_age=600,
        ssl_require=not DEBUG,  # на Render лучше SSL
    )
}


# ---------- auth password validators ----------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# ---------- i18n ----------
LANGUAGE_CODE = "ru"
TIME_ZONE = "Europe/Vaduz"
USE_I18N = True
USE_TZ = True


# ---------- static & media ----------
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "projects" / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# WhiteNoise: чтобы статика работала быстро и с кешем
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
