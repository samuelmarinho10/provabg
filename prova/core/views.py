from django.shortcuts import render

def inicial(request):
    return render(request, 'index.html')

def formacoes(request):
    return render(request, 'formacoes.html')

def projetos(request):
    return render(request, 'projetos.html')