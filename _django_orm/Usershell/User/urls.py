from django.urls import path

from . import views

# app_name gives these routes a namespace: {% url 'first_app:show' 5 %}
app_name = "User"

urlpatterns = [
    path("", views.index, name="index"),                        # /
    
]
