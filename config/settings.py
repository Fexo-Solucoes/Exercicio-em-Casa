"""Configurações principais do projeto Exercícios em Casa."""
from pathlib import Path

# BASE_DIR representa a pasta raiz do projeto, onde está manage.py.
BASE_DIR = Path(__file__).resolve().parent.parent

# Chave usada apenas no ambiente de estudo. Em produção, deve ser secreta.
SECRET_KEY = "django-insecure-projeto-final-exercicios-em-casa"

# DEBUG=True mostra erros detalhados durante o aprendizado.
DEBUG = True

# Vazio permite testar em localhost no computador.
ALLOWED_HOSTS = []

# Aplicativos que o projeto utiliza.
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",          # Sistema de usuários e senhas.
    "django.contrib.contenttypes",
    "django.contrib.sessions",      # Mantém o usuário conectado.
    "django.contrib.messages",
    "django.contrib.staticfiles",   # Controla CSS, imagens e vídeos.
    "treinos",                      # Nosso aplicativo principal.
]

# Recursos que processam cada pedido feito pelo navegador.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Arquivo que contém os endereços principais do site.
ROOT_URLCONF = "config.urls"

# Configuração dos arquivos HTML (templates).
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

WSGI_APPLICATION = "config.wsgi.application"

# Banco de dados simples. O arquivo db.sqlite3 será criado automaticamente.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Para este projeto escolar, mantemos a configuração de senha simples.
AUTH_PASSWORD_VALIDATORS = []

# Idioma e fuso horário do Brasil.
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"
USE_I18N = True
USE_TZ = True

# Endereço dos arquivos CSS, imagens e vídeos.
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]

# Após entrar ou sair, o usuário volta para a página inicial.
LOGIN_REDIRECT_URL = "inicio"
LOGOUT_REDIRECT_URL = "inicio"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
