"""Liga os endereços digitados no navegador às páginas do projeto."""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Envia os endereços do site para o arquivo treinos/urls.py.
    path("", include("treinos.urls")),
    # Usa o sistema de login do Django e o nosso arquivo templates/login.html.
    path("contas/login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("contas/logout/", auth_views.LogoutView.as_view(), name="logout"),
]
