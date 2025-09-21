from django.urls import path
from . import views

urlpatterns = [
    path('', views.front_controller, name='front'),
    path('index/', views.index, name='index'),
    path('problema/', views.problema, name='problema'),
    path('solucao/', views.solucao, name='solucao'),
    path('autor/', views.autor, name='autor'),
]
