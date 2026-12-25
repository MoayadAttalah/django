# your_app/urls.py
from django.urls import path
from . import views

# Optional: prevents URL name collisions across different apps
app_name = 'farms'

urlpatterns = [
    path('', views.index, name='index'),
    path('process_money', views.process, name='process'),
    path('restart', views.restart, name='restart')
   
]