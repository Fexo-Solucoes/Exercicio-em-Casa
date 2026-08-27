"""Registra os clientes no painel administrativo do Django."""

from django.contrib import admin

from .models import Cliente


# Faz o cadastro de clientes aparecer no endereço /admin/.
admin.site.register(Cliente)
