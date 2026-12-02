
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Medico
from .forms import MedicoForm

def lista_medicos(request):

    medicos = Medico.objects.all()

    total_medicos = medicos.count()
    total_ativos = medicos.filter(ativo=True).count()

    total_inativos = total_medicos - total_ativos

    contexto = {
        'medicos': medicos,
        'total_medicos': total_medicos,
        'total_ativos': total_ativos,
        'total_inativos': total_inativos,
    }

    return render(request, 'medicos/lista.html', contexto)


def cadastrar_medico(request):

    if request.method == 'POST':
        form = MedicoForm(request.POST)

        if form.is_valid():
            medico = form.save()

            messages.success(
                request,
                f'Médico {medico.nome_completo} cadastrado com sucesso!'
            )

            return redirect('lista_medicos')

    else:
        form = MedicoForm()

    contexto = {
        'form': form,
        'titulo': 'Cadastrar Médico',
    }

    return render(request, 'medicos/formulario.html', contexto)

def editar_medico(request, pk):

    medico = get_object_or_404(Medico, pk=pk)

    if request.method == 'POST':
        form = MedicoForm(request.POST, instance=medico)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Dados do médico atualizados com sucesso!'
            )

            return redirect('lista_medicos')

    else:
        form = MedicoForm(instance=medico)

    contexto = {
        'form': form,
        'titulo': 'Editar Médico',
    }

    return render(request, 'medicos/formulario.html', contexto)

def alterar_status_medico(request, pk):

    if request.method == 'POST':

        medico = get_object_or_404(Medico, pk=pk)

        medico.ativo = not medico.ativo
        medico.save(update_fields=['ativo'])

        messages.success(
            request,
            'Situação do médico alterada com sucesso!'
        )

    return redirect('lista_medicos')
