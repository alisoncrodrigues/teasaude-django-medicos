
from django.urls import path
from . import views


urlpatterns = [

    path('', views.lista_medicos, name='lista_medicos'),

    path('novo/', views.cadastrar_medico, name='cadastrar_medico'),

    path('editar/<int:pk>/', views.editar_medico, name='editar_medico'),

    path('status/<int:pk>/', views.alterar_status_medico, name='alterar_status_medico'),

]
