from django.urls import path
from . import views

app_name = 'veterinaria'

urlpatterns = [
    path('', views.login, name='login'),
    path('registro/', views.registro, name='registro'),
]