
from django.contrib import admin
from .models import Medico


@admin.register(Medico)
class MedicoAdmin(admin.ModelAdmin):

    list_display = (
        "nome_completo",
        "crm",
        "especialidade",
        "email",
        "telefone",
        "ativo",
        "data_cadastro",
    )

    search_fields = (
        "nome_completo",
        "crm",
        "especialidade",
    )

    list_filter = (
        "ativo",
        "especialidade",
    )

    ordering = ("nome_completo",)
