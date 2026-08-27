"""Identifica o aplicativo treinos para o projeto Django."""
from django.apps import AppConfig


class TreinosConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "treinos"
