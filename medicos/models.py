
from django.db import models


class Medico(models.Model):

    nome_completo = models.CharField(
        max_length=150,
        verbose_name="Nome completo"
    )

    crm = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="CRM"
    )

    especialidade = models.CharField(
        max_length=100,
        verbose_name="Especialidade"
    )

    email = models.EmailField(
        blank=True,
        verbose_name="E-mail"
    )

    telefone = models.CharField(
        max_length=20,
        blank=True,
        verbose_name="Telefone"
    )

    ativo = models.BooleanField(
        default=True,
        verbose_name="Médico ativo"
    )

    data_cadastro = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Data de cadastro"
    )

    class Meta:
        verbose_name = "Médico"
        verbose_name_plural = "Médicos"
        ordering = ["nome_completo"]

    def __str__(self):
        return self.nome_completo
