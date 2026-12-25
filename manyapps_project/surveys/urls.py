from django.urls import path
from . import views
app_name = "surveys"
urlpatterns = [
path("surveys", views.root, name="root"),
path("surveys/new",views.index,name="index"),

]

