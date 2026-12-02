# TeaSaúde — Gerenciamento de Médicos

## 1. Sobre o projeto

O TeaSaúde é um sistema de gestão em saúde desenvolvido como Projeto Integrador do curso de Análise e Desenvolvimento de Sistemas (ADS).

Este módulo foi desenvolvido individualmente utilizando Django e tem como objetivo gerenciar os profissionais médicos cadastrados no sistema.

A aplicação permite realizar operações de cadastro, consulta, edição e alteração da situação dos médicos, com armazenamento das informações em banco de dados SQLite.

## 2. Tecnologias utilizadas

- Python
- Django 6.1.3
- SQLite
- HTML5
- CSS3
- Django ORM
- Django Forms
- Django Admin

## 3. Funcionalidades implementadas

- Cadastro de médicos.
- Listagem dos médicos cadastrados.
- Edição dos dados dos médicos.
- Controle de médicos ativos e inativos.
- Indicadores de quantidade de médicos cadastrados, ativos e inativos.
- Validação dos formulários.
- Persistência dos dados no SQLite.
- Painel administrativo Django.

## 4. Estrutura do projeto

```text
teasaude-django/
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── medicos/
│   ├── migrations/
│   ├── static/medicos/
│   │   └── style.css
│   ├── templates/medicos/
│   │   ├── lista.html
│   │   └── formulario.html
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── venv/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

## 5. Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git (opcional).

### Passo 1 — Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd teasaude-django
```

### Passo 2 — Criar o ambiente virtual

No Windows:

```powershell
py -m venv venv
```

### Passo 3 — Ativar o ambiente virtual

```powershell
.\venv\Scripts\Activate.ps1
```

### Passo 4 — Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### Passo 5 — Aplicar as migrations

```powershell
python manage.py migrate
```

### Passo 6 — Criar um administrador

```powershell
python manage.py createsuperuser
```

### Passo 7 — Executar o servidor

```powershell
python manage.py runserver
```

Acesse a aplicação pelo navegador:

- Gerenciamento de médicos: http://127.0.0.1:8000/medicos/
- Administração Django: http://127.0.0.1:8000/admin/

## 6. Testes automatizados

O projeto possui testes automatizados desenvolvidos utilizando o framework de testes do Django.

Para executar:

```powershell
python manage.py test medicos
```

Os cinco testes implementados verificam:

- Listagem de médicos.
- Cadastro de médicos.
- Edição de informações.
- Ativação de médicos.
- Proteção contra alteração de situação por requisições GET.

**Resultado validado:** 5 testes executados e aprovados.

## 7. Banco de dados

A aplicação utiliza SQLite integrado ao Django ORM.

O modelo Médico contém informações como nome completo, CRM, especialidade, e-mail, telefone, situação e data de cadastro.

O CRM possui restrição de unicidade para evitar cadastros duplicados.

## 8. Responsabilidade individual

Desenvolvimento do módulo de gerenciamento de médicos do Projeto Integrador TeaSaúde.

Curso: Análise e Desenvolvimento de Sistemas (ADS).
