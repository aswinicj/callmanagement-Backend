from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


# ================= SECURITY =================
SECRET_KEY = "django-insecure-your-secret-key"
DEBUG = True

ALLOWED_HOSTS = ["127.0.0.1", "localhost"]


# ================= APPS =================
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # CUSTOM APPS
    "accounts",
    "calls",
    "dashboard",

    # CORS
    "corsheaders",
]


# ================= MIDDLEWARE =================
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",  # MUST FIRST

    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",

    "django.middleware.csrf.CsrfViewMiddleware",

    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ================= ROOT URL =================
ROOT_URLCONF = "core.urls"


# ================= TEMPLATES =================
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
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


WSGI_APPLICATION = "core.wsgi.application"


# ================= DATABASE =================
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# ================= AUTH USER MODEL =================
AUTH_USER_MODEL = "accounts.CustomUser"


# ================= AUTH BACKENDS =================
AUTHENTICATION_BACKENDS = [
    "django.contrib.auth.backends.ModelBackend"
]


# ================= PASSWORD VALIDATION =================
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# ================= INTERNATIONAL =================
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True


# ================= STATIC =================
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]


# ================= LOGIN =================
LOGIN_URL = "/login/"
LOGIN_REDIRECT_URL = "/dashboard/"
LOGOUT_REDIRECT_URL = "/login/"


# ================= CORS + REACT FIX =================
CORS_ALLOW_CREDENTIALS = True

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
]

CSRF_TRUSTED_ORIGINS = [
    "http://localhost:3000",
]


# ================= SESSION + CSRF FIX =================
SESSION_COOKIE_SAMESITE = "None"   # 🔥 IMPORTANT
SESSION_COOKIE_SECURE = False      # True in production (HTTPS)

CSRF_COOKIE_SAMESITE = "None"      # 🔥 IMPORTANT
CSRF_COOKIE_SECURE = False         # True in production (HTTPS)

SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = False


# ================= DEFAULT =================
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"