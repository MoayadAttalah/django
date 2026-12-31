from django.shortcuts import render,redirect
from django.http import HttpResponse

# Create your views here.

def index(request):
    return HttpResponse("placeholder to display all the list of users later.")

def new(request):
    return redirect("/users/register")
def login(request):
    return HttpResponse("placeholder for users to log in.")
def register(request):
    return HttpResponse("placeholder for users to create a new user record.")









