import os
from .settings import *

# Isolated local restoration database
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "jobcode_restore_test",
        "USER": "jobcode_verify_user",
        "PASSWORD": os.environ["JOBCODE_VERIFY_PASSWORD"],
        "HOST": "127.0.0.1",
        "PORT": "3306",
        "OPTIONS": {
            "charset": "utf8mb4",
        },
    }
}

DATABASE_ROUTERS = []

# Avoid external cache connections
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "jobcode-restore-verification",
    }
}

# Isolate Celery
CELERY_BROKER_URL = "memory://"
CELERY_RESULT_BACKEND = "cache+memory://"
CELERY_BEAT_SCHEDULE = {}
CELERY_TASK_ALWAYS_EAGER = False

# Avoid sending real emails
EMAIL_BACKEND = "django.core.mail.backends.dummy.EmailBackend"

DEBUG = False