from django.urls import path
from . import views
app_name = "surveys"
urlpatterns = [
path("", views.root, name="root"),
path("new",views.index,name="index"),

]

