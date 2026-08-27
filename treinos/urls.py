"""Endereços próprios do aplicativo treinos."""
from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("exercicio-abdomen/", views.abdomen, name="abdomen"),
    path("exercicio-biceps/", views.biceps, name="biceps"),
    path("queimando-gordura/", views.gordura, name="gordura"),
    path("cadastro/", views.cadastro, name="cadastro"),
    # Endereços da área administrativa de clientes.
    path("administracao/clientes/", views.lista_clientes, name="lista_clientes"),
    path("administracao/clientes/<int:cliente_id>/editar/", views.editar_cliente, name="editar_cliente"),
    path("administracao/clientes/<int:cliente_id>/excluir/", views.excluir_cliente, name="excluir_cliente"),
]
