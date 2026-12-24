from . import views
from django.urls import path

app_name = "servay"
urlpatterns = [
path("", views.index, name="index"),
path("result", views.result, name="result"),

]
