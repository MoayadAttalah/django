from . import views
from django.urls import path 


app_name = 'counter'

urlpatterns = [
    # Root of the app
    path('', views.index, name='index'),
    path('reset', views.reset, name='reset'),
    path('incrementby2', views.incrementby2, name='incrementby2'),
    path('increment_from_form', views.increment_from_form, name='increment_from_form'),
    
]