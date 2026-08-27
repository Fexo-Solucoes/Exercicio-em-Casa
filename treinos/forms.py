"""Formulários usados pela área administrativa do projeto."""

from django import forms
from django.contrib.auth import get_user_model


# get_user_model() devolve a classe de usuário configurada no Django.
Usuario = get_user_model()


class ClienteForm(forms.ModelForm):
    """Formulário simples para o administrador editar um cliente."""

    class Meta:
        # Este formulário trabalha com a tabela de usuários do Django.
        model = Usuario

        # A senha não aparece aqui por segurança.
        fields = ["username", "first_name", "last_name", "email", "is_active"]

        # Textos apresentados ao lado dos campos.
        labels = {
            "username": "Nome de usuário",
            "first_name": "Nome",
            "last_name": "Sobrenome",
            "email": "E-mail",
            "is_active": "Cliente ativo",
        }

        # Pequenas orientações exibidas no formulário.
        help_texts = {
            "username": "Use letras, números e os sinais @ . + - _",
            "is_active": "Desmarque para impedir o acesso sem excluir o cadastro.",
        }
