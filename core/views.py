from django.shortcuts import render
from django.http import HttpRequest

def front_controller(request: HttpRequest):
    
    common = {'site_name': 'PetShop Helper'}

    return index(request, extra_context=common)

def index(request, extra_context=None):
    context = {'title': 'Bem-vindo ao PetShop!'}
    if extra_context:
        context.update(extra_context)
    return render(request, 'index.html', context)

def problema(request):
    context = {
        'title': 'Descrição do Problema',
    }
    return render(request, 'problema.html', context)

def solucao(request):
    context = {
        'title': 'Solução Proposta',
    }
    return render(request, 'solucao.html', context)

def autor(request):
    context = {
        'title': 'Autor',
        'nome': 'Seu Nome Aqui',
        'mini_curriculo': 'Estudante do IFCE, 3º semestre - cursando Informática para Internet.'
    }
    return render(request, 'autor.html', context)
