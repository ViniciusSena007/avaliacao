from django.shortcuts import render
from .models import Produto

def inicio(request):
    return render(request, 'loja/inicio.html')

def sobre(request):
    return render(request, 'loja/sobre.html')

def cadastro(request):
    return render(request, 'loja/cadastro.html')

def catalogo(request):
    return render(request, 'loja/catalogo.html')

def catalogo(request):
    produtos = Produto.objects.all()

    return render(request, 'loja/catalogo.html', {
        'produtos': produtos})
# Create your views here.
