# myapp/urls.py
from django.urls import path
from . import views

app_name = "game" 
urlpatterns = [
    path("", views.index, name="index"),
    path("playagin", views.play_agin, name="play_agin"),
    
]