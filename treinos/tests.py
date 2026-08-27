"""Testes automáticos da área administrativa de clientes."""

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


Usuario = get_user_model()


class AdministracaoClientesTests(TestCase):
    def setUp(self):
        self.administrador = Usuario.objects.create_superuser(
            username="administrador_teste",
            password="SenhaSegura123",
        )
        self.cliente = Usuario.objects.create_user(
            username="cliente_teste",
            email="cliente@teste.com",
            password="SenhaCliente123",
        )

    def test_cliente_comum_nao_acessa_lista(self):
        self.client.force_login(self.cliente)
        resposta = self.client.get(reverse("lista_clientes"))
        self.assertEqual(resposta.status_code, 302)

    def test_administrador_acessa_lista(self):
        self.client.force_login(self.administrador)
        resposta = self.client.get(reverse("lista_clientes"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "cliente_teste")
        # O nome do administrador aparece na saudação do cabeçalho,
        # mas não pode aparecer dentro da lista de clientes consultada.
        self.assertNotIn(self.administrador, resposta.context["clientes"])

    def test_administrador_edita_cliente(self):
        self.client.force_login(self.administrador)
        resposta = self.client.post(
            reverse("editar_cliente", args=[self.cliente.id]),
            {
                "username": "cliente_editado",
                "first_name": "Cliente",
                "last_name": "Atualizado",
                "email": "novo@teste.com",
                "is_active": "on",
            },
        )
        self.assertRedirects(resposta, reverse("lista_clientes"))
        self.cliente.refresh_from_db()
        self.assertEqual(self.cliente.username, "cliente_editado")

    def test_administrador_exclui_cliente_por_post(self):
        self.client.force_login(self.administrador)
        resposta = self.client.post(
            reverse("excluir_cliente", args=[self.cliente.id])
        )
        self.assertRedirects(resposta, reverse("lista_clientes"))
        self.assertFalse(Usuario.objects.filter(id=self.cliente.id).exists())
