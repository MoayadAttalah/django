from django.urls import path
from . import views
app_name = "routing"
urlpatterns = [
path("", views.root, name="root"),
path("blog",views.index,name="index"),
path("blog/new",views.new,name="new"),
path("blog/create",views.create,name="create"),
path("blog/<int:number>",views.show,name="show"),
path("blog/<int:number>/edit",views.show,name="edit"),
path("blog/<int:number>/delete",views.distroy,name="distroy"),
path("blog/json",views.jresponse,name="jresponse"),






]

