from django.shortcuts import render,redirect 
from django.http import HttpResponse,JsonResponse

# Create your views here.


def root(request):
    
    return redirect("/blog")



def index(request):
    
    return HttpResponse("{}")


def new(request):
    
    return HttpResponse("{}")


def create(request):
    return redirect("/")


def show(request,number):
    return HttpResponse(f"{number}")
    
    
def edit(request,number):
    
    return HttpResponse(f"{number}")
    
    
def distroy(request,number):
    return redirect("/blog")

def jresponse(request):
    return JsonResponse({"name":"moayad","age":"26"})
 
