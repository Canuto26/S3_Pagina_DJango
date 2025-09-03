from django.urls import path
from .views import (
    PersonaList, PersonaByDocumento, ActualizarPersona, CrearPersona
)

urlpatterns = [
    path('personas/', PersonaList.as_view(), name='persona-list'),
    path('personas/crear/', CrearPersona.as_view(), name='crear-persona'),
    path('personas/actualizar/<int:pk>/', ActualizarPersona.as_view(), name='actualizar-persona'),
    path('personas/documento/<str:documento>/', PersonaByDocumento.as_view(), name='persona-por-documento'),
]
