from django.urls import path
from . import views
app_name = "User"

urlpatterns = [
    path("",views.index,name='index'),
    path("process",views.process,name='process'),
    path("delete",views.delete,name="delete")
    
]
