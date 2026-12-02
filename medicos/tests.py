
from django.test import TestCase
from django.urls import reverse

from .models import Medico


class MedicoTests(TestCase):

    def setUp(self):
        """
        Prepara um médico para os testes.
        """
        self.medico = Medico.objects.create(
            nome_completo="Bruno Almeida",
            crm="654321",
            especialidade="Neurologia",
            email="bruno.medicoteste@example.com",
            telefone="81977776666",
            ativo=False
        )

    def test_listar_medicos(self):
        """
        Verifica se a listagem apresenta os médicos.
        """
        response = self.client.get(
            reverse("lista_medicos")
        )

        self.assertEqual(response.status_code, 200)

        self.assertContains(
            response,
            "Bruno Almeida"
        )

        self.assertEqual(
            response.context["total_medicos"], 1
        )

    def test_cadastrar_medico(self):
        """
        Verifica o cadastro de um novo médico.
        """
        dados = {
            "nome_completo": "Ana Souza",
            "crm": "777777",
            "especialidade": "Psicologia",
            "email": "ana.teste@example.com",
            "telefone": "81999999999",
            "ativo": "on"
        }

        response = self.client.post(
            reverse("cadastrar_medico"),
            dados
        )

        self.assertRedirects(
            response,
            reverse("lista_medicos")
        )

        self.assertTrue(
            Medico.objects.filter(crm="777777").exists()
        )

    def test_editar_medico(self):
        """
        Verifica a atualização dos dados.
        """
        dados = {
            "nome_completo": "Bruno Almeida",
            "crm": "654321",
            "especialidade": "Neurologia",
            "email": "bruno.medicoteste@example.com",
            "telefone": "81988887777"
        }

        response = self.client.post(
            reverse(
                "editar_medico",
                kwargs={"pk": self.medico.pk}
            ),
            dados
        )

        self.assertRedirects(
            response,
            reverse("lista_medicos")
        )

        self.medico.refresh_from_db()

        self.assertEqual(
            self.medico.telefone,
            "81988887777"
        )

        self.assertFalse(self.medico.ativo)

    def test_ativar_medico(self):
        """
        Verifica a ativação de um médico inativo.
        """
        response = self.client.post(
            reverse(
                "alterar_status_medico",
                kwargs={"pk": self.medico.pk}
            )
        )

        self.assertRedirects(
            response,
            reverse("lista_medicos")
        )

        self.medico.refresh_from_db()

        self.assertTrue(self.medico.ativo)

    def test_acesso_get_nao_altera_status(self):
        """
        Garante que uma requisição GET
        não altere a situação do médico.
        """
        response = self.client.get(
            reverse(
                "alterar_status_medico",
                kwargs={"pk": self.medico.pk}
            )
        )

        self.assertRedirects(
            response,
            reverse("lista_medicos")
        )

        self.medico.refresh_from_db()

        self.assertFalse(self.medico.ativo)
