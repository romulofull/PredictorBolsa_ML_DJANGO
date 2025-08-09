from django.urls import path
from .views import obtener_predicciones

urlpatterns = [
    path('predicciones/', obtener_predicciones),
]