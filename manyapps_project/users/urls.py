from django.urls import path
from . import views
app_name = "users"
urlpatterns = [
path("users", views.root, name="root"),
path("users/new",views.new,name="new"),
path("login",views.login,name="login"),
path("register",views.register,name="register"),

]

