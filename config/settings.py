"""Pengaturan utama Django, seperti aplikasi, database, keamanan, dan template."""

from pathlib import Path

# Path dasar proyek; dipakai agar lokasi file tidak bergantung pada folder
# tempat perintah Django dijalankan.
BASE_DIR = Path(__file__).resolve().parent.parent


# Pengaturan dasar ini ditujukan untuk belajar lokal, bukan siap produksi.
# Periksa checklist deployment Django sebelum aplikasi dipublikasikan.

# SECRET_KEY dipakai Django untuk menandatangani data keamanan.
# Nilai di bawah hanya untuk pengembangan; gunakan environment variable rahasia
# yang berbeda sebelum aplikasi dipublikasikan ke lingkungan produksi.
SECRET_KEY = 'django-insecure-_pe5a^y_(nna_zo23do1er$2))@s#1qm4@m5f&ipu_52p-5wv0'

# DEBUG menampilkan halaman error rinci untuk membantu pengembangan.
# Matikan di produksi agar detail internal aplikasi tidak terlihat pengguna.
DEBUG = True

# Daftar host/domain yang boleh mengirim request ke aplikasi.
# Isi dengan domain aplikasi ketika melakukan deployment.
ALLOWED_HOSTS = []


# Daftar aplikasi yang diaktifkan dalam proyek.

INSTALLED_APPS = [
    # Aplikasi bawaan Django untuk admin, autentikasi, sesi, dan file statis.
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Konfigurasi aplikasi produk milik proyek ini.
    'produk.apps.ProdukConfig',
]

# Middleware memproses request/response secara berurutan, misalnya untuk
# keamanan, sesi pengguna, proteksi CSRF, autentikasi, dan pesan.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

# Django memakai template engine ini dan mencari template di dalam folder
# ``templates`` setiap aplikasi karena APP_DIRS diaktifkan.
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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

WSGI_APPLICATION = 'config.wsgi.application'


# Konfigurasi koneksi database.
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        # SQLite menyimpan database dalam satu file, cocok untuk belajar lokal.
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Validator password bawaan yang dipakai oleh fitur autentikasi Django.
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    # Aturan ini diperiksa saat password diproses lewat fasilitas auth Django.
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Bahasa dan zona waktu untuk teks serta tanggal/waktu yang ditampilkan.
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'id'

# Zona waktu digunakan Django ketika menyimpan dan menampilkan waktu.
TIME_ZONE = 'Asia/Jakarta'

# Aktifkan terjemahan dan simpan waktu secara timezone-aware (umumnya UTC).
USE_I18N = True

USE_TZ = True


# URL dasar untuk file statis seperti CSS, JavaScript, dan gambar.
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'

# Tipe primary key default untuk model yang tidak mendefinisikannya sendiri.
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
