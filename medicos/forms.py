
from django import forms
from .models import Medico


class MedicoForm(forms.ModelForm):

    class Meta:
        model = Medico

        fields = [
            'nome_completo',
            'crm',
            'especialidade',
            'email',
            'telefone',
            'ativo',
        ]

        labels = {
            'nome_completo': 'Nome completo',
            'crm': 'CRM',
            'especialidade': 'Especialidade',
            'email': 'E-mail',
            'telefone': 'Telefone',
            'ativo': 'Médico ativo',
        }

        widgets = {
            'nome_completo': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'crm': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'especialidade': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
            'email': forms.EmailInput(
                attrs={'class': 'form-control'}
            ),
            'telefone': forms.TextInput(
                attrs={'class': 'form-control'}
            ),
        }
