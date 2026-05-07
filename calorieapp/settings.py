import os
from pathlib import Path

# ১. BASE_DIR এবং পাথ সেটআপ
BASE_DIR = Path(__file__).resolve().parent.parent

# ২. SECRET_KEY: সার্ভারের জন্য এনভায়রনমেন্ট ভ্যারিয়েবল থেকে নিবে
# লোকাল কম্পিউটারে রান করার জন্য তোমার আগের কী-টি ডিফল্ট হিসেবে রাখা হয়েছে
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-+&ska(c9xs!t!gj#e%-u&7gbuo9bw93t#l0bold5h6_)im05$k')

# ৩. DEBUG: প্রোডাকশনে এটি False করা ভালো, তবে আপাতত Render-এ টেস্টের জন্য True রাখা যায়
DEBUG = True

# ৪. ALLOWED_HOSTS: সব হোস্ট অ্যালাউ করা হয়েছে যাতে Render-এ সমস্যা না হয়
ALLOWED_HOSTS = ['*']

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # My apps
    'caloriecounter',
    # Crispy forms
    "crispy_forms",
    "crispy_bootstrap5",
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    # ৫. WhiteNoise Middleware (Static ফাইলের জন্য এটি একদম উপরে থাকতে হয়)
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'calorieapp.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # ৬. Templates Directory
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'calorieapp.wsgi.application'

# Database (আপাতত SQLite থাকছে, Render-এ এটি রিফ্রেশ করলে ডাটা মুছে যাবে)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# ৭. Static files (CSS, JavaScript, Images) সেটআপ
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

# ৮. WhiteNoise Storage (এটি ফাইলগুলোকে ছোট ও ফাস্ট করবে)
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ৯. Media files (ইউজার যদি কোনো ছবি আপলোড করে)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# User Model and Login Settings
AUTH_USER_MODEL = 'caloriecounter.User'
LOGIN_URL = 'login'

# Crispy for django form
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'