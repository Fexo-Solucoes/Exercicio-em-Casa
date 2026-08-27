"""Funções que recebem um pedido do navegador e devolvem uma página HTML."""
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ClienteForm


# Recebe a classe de usuário que já acompanha o Django.
Usuario = get_user_model()


def somente_superusuario(usuario):
    """Retorna True apenas quando o usuário é um administrador principal."""
    return usuario.is_authenticated and usuario.is_superuser


def inicio(request):
    # Abre o arquivo templates/index.html.
    return render(request, "index.html")


def abdomen(request):
    # Cada tipo de treino possui seu próprio arquivo HTML para facilitar o estudo.
    return render(request, "abdomen.html")


def biceps(request):
    # Abre o arquivo templates/biceps.html.
    return render(request, "biceps.html")


def gordura(request):
    # Abre o arquivo templates/queimando_gordura.html.
    return render(request, "queimando_gordura.html")


def cadastro(request):
    # Se o formulário foi enviado, recebe e verifica os dados.
    if request.method == "POST":
        formulario = UserCreationForm(request.POST)
        if formulario.is_valid():
            usuario = formulario.save()  # Grava o novo usuário no banco.
            login(request, usuario)       # Já deixa o novo usuário conectado.
            return redirect("inicio")
    else:
        # Se a página acabou de abrir, cria um formulário vazio.
        formulario = UserCreationForm()
    return render(request, "cadastro.html", {"formulario": formulario})


@user_passes_test(somente_superusuario, login_url="login")
def lista_clientes(request):
    """Lista e pesquisa somente os clientes, sem mostrar administradores."""
    clientes = Usuario.objects.filter(is_superuser=False).order_by("username")
    busca = request.GET.get("busca", "").strip()

    if busca:
        # Q permite pesquisar o mesmo texto em vários campos.
        clientes = clientes.filter(
            Q(username__icontains=busca)
            | Q(first_name__icontains=busca)
            | Q(last_name__icontains=busca)
            | Q(email__icontains=busca)
        )

    return render(
        request,
        "administracao/lista_clientes.html",
        {"clientes": clientes, "busca": busca},
    )


@user_passes_test(somente_superusuario, login_url="login")
def editar_cliente(request, cliente_id):
    """Permite editar nome, e-mail e situação ativa de um cliente."""
    cliente = get_object_or_404(Usuario, id=cliente_id, is_superuser=False)

    if request.method == "POST":
        formulario = ClienteForm(request.POST, instance=cliente)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "Os dados do cliente foram atualizados.")
            return redirect("lista_clientes")
    else:
        # instance=cliente preenche o formulário com os dados atuais.
        formulario = ClienteForm(instance=cliente)

    return render(
        request,
        "administracao/editar_cliente.html",
        {"formulario": formulario, "cliente": cliente},
    )


@user_passes_test(somente_superusuario, login_url="login")
def excluir_cliente(request, cliente_id):
    """Pede confirmação e exclui um cliente somente por envio POST."""
    cliente = get_object_or_404(Usuario, id=cliente_id, is_superuser=False)

    if request.method == "POST":
        nome_cliente = cliente.username
        cliente.delete()
        messages.success(request, f'O cliente "{nome_cliente}" foi excluído.')
        return redirect("lista_clientes")

    return render(
        request,
        "administracao/confirmar_exclusao_cliente.html",
        {"cliente": cliente},
    )
