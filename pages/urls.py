# pages/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # URL da Home (Existente)
    path('', views.home_page_view, name='home'),
    
    # A NOSSA NOVA URL (A VERIFICAR)
    # Confirma que tens o 'name="about"' no final desta linha
    path('sobre/', views.about_page_view, name='about'),
]