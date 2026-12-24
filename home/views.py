from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.apps import apps

from .models import *
from .forms import *

def index(request):
    return render(request,'index.html')



################################ VIEWS PARA CATEGORIA #########################################
def categoria(request):
    contexto = {
        'lista': Categoria.objects.all().order_by('-id'),
    }
    return render(request, 'categoria/lista.html',contexto)

def form_categoria(request):
    if request.method == 'POST':
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Operação realizada com sucesso!')
            return redirect('categoria')
    else:
        form = CategoriaForm()

    contexto = {
        'form': form,
    }
    return render(request, 'categoria/formulario.html', contexto)

def recarregar_categoria(request):
    
    return redirect('categoria')

def editar_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
    except Categoria.DoesNotExist:
        messages.error(request, 'Operação não encontrada.')
        return redirect('categoria')

    
    if request.method == 'POST':
        form = CategoriaForm(request.POST, instance=categoria)
        if form.is_valid():
            categoria = form.save()
            messages.success(request, 'Operação realizada com sucesso!')
            return redirect('categoria')
    else:
        form = CategoriaForm(instance=categoria)

    return render(request, 'categoria/formulario.html', {'form': form,})

def remover_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
        messages.success(request, 'Categoria removida com sucesso!')
    except Categoria.DoesNotExist:
        messages.error(request, 'Categoria não encontrada.')
        return redirect('categoria')
    categoria.delete()
    return redirect('categoria')

def detalhes_categoria(request, id):
    try:
        categoria = Categoria.objects.get(pk=id)
    except Categoria.DoesNotExist:
        messages.error(request, 'Categoria não encontrada.')
        return redirect('categoria')

    contexto = {
            'categoria': categoria,
        }
    return render(request, 'categoria/detalhes.html', contexto)


######################################### VIEWS PARA CLIENTE #########################################
def cliente(request):
    contexto = {
        'lista': Cliente.objects.all().order_by('-id'),
    }
    return render(request, 'cliente/lista.html',contexto)


def form_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            cliente = form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('cliente')
        else:
            messages.error(request, 'Erro ao salvar o registro')
    else:
        form = ClienteForm()

    return render(request, 'cliente/form.html', {'form': form,})

def editar_cliente(request, id):
    try:
        cliente = Cliente.objects.get(pk=id)
    except Cliente.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('cliente')

    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            cliente = form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('cliente')
        else:
            messages.error(request, 'Erro ao salvar o registro')
    else:
        form = ClienteForm(instance=cliente)

    return render(request, 'cliente/form.html', {'form': form,})

def remover_cliente(request, id):
    try:
        cliente = Cliente.objects.get(pk=id)
        messages.success(request, 'Registro removido com sucesso!')
    except Cliente.DoesNotExist:
        messages.error(request, 'Registro não encontrado.')
        return redirect('cliente')
    cliente.delete()
    return redirect('cliente')








######################################## VIEWS PARA PRODUTO #########################################
def produto(request):
    contexto = {
        'lista': Produto.objects.all().order_by('-id'),
    }
    return render(request, 'produto/lista.html', contexto)

def form_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():
            produto = form.save()
            messages.success(request, 'Operação realizada com Sucesso')
            return redirect('produto')
        else:
            messages.error(request, 'Erro ao salvar o registro')
    else:
        form = ProdutoForm()

    return render(request, 'produto/form.html', {'form': form})

def editar_produto(request, id):
    try:
        produto = Produto.objects.get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado')
        return redirect('produto')
    
    if request.method == 'POST':
        form = ProdutoForm(request.POST, instance=produto)
        if form.is_valid():
            produto = form.save()
            messages.success(request, 'Operação realizado com Sucesso')
            return redirect('produto')
        else:
            messages.error(request, 'Erro ao salvar o registro')
    else:
        form = ProdutoForm(instance=produto)

    return render(request, 'produto/form.html', {'form': form})

def remover_produto(request, id):
    try:
        produto = Produto.objects.get(pk=id)
        messages.success(request, 'Registro removido com sucesso!')
    except Produto.DoesNotExist:
        messages.error(request, 'Registro não encontrado.')
    produto.delete()
    return redirect('produto')

def detalhes_produto(request, id):
    try:
        detalhes = Produto.objects.get(pk=id)
    except Produto.DoesNotExist:
        messages.error(request, 'Produto não encontrado.')
        return redirect('produto')

    contexto = {
        'produto': detalhes
    }

    return render(request, 'produto/detalhes.html', contexto)

def ajustar_estoque(request, id):
    produto = produto = Produto.objects.get(pk=id)
    estoque = produto.estoque # pega o objeto estoque relacionado ao produto
    if request.method == 'POST':
        form = EstoqueForm(request.POST, instance=estoque)
        if form.is_valid():
            estoque = form.save()
            lista = []
            lista.append(estoque.produto) 
            return render(request, 'produto/lista.html', {'lista': lista})
    else:
         form = EstoqueForm(instance=estoque)
    return render(request, 'produto/estoque.html', {'form': form,})

def teste1(request):
     return render(request, 'testes/teste1.html')

def teste2(request):
    return  render(request, 'testes/teste2.html')


def buscar_dados(request, app_modelo):
    termo = request.GET.get('q', '') # pega o termo digitado
    try:
        # Divida o app e o modelo
        app, modelo = app_modelo.split('.')
        modelo = apps.get_model(app, modelo)
    except LookupError:
        return JsonResponse({'error': 'Modelo não encontrado'}, status=404)
    
    # Verifica se o modelo possui os campos 'nome' e 'id'
    if not hasattr(modelo, 'nome') or not hasattr(modelo, 'id'):
        return JsonResponse({'error': 'Modelo deve ter campos "id" e "nome"'}, status=400)
    
    resultados = modelo.objects.filter(nome__icontains=termo)
    dados = [{'id': obj.id, 'nome': obj.nome} for obj in resultados]
    return JsonResponse(dados, safe=False)


