from django.urls import path
from .views import (
    PersonaList, PersonaByDocumento, ActualizarPersona, CrearPersona
)

urlpatterns = [
    # Operaciones de personas
    path('personas/', PersonaList.as_view(), name='persona-list'),           # GET: listar todas
    path('personas/crear/', CrearPersona.as_view(), name='persona-create'),  # POST: crear nueva
    path('personas/<int:pk>/', ActualizarPersona.as_view(), name='persona-update'),  # PUT: actualizar
    path('personas/buscar/<str:documento>/', PersonaByDocumento.as_view(), name='persona-search'),
]
