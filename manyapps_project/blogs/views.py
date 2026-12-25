from django.shortcuts import render

# Create your views here.
from django.shortcuts import render,redirect 
from django.http import HttpResponse,JsonResponse

# Create your views here.


def root(request):
    
    return redirect("/blog")



def index(request):
    
    return HttpResponse("placeholder to later display a list of all blogs")


def new(request):
    
    return HttpResponse("{placeholder to display a new form to create a new blog}")


def create(request):
    return redirect("/")


def show(request,number):
    return HttpResponse(f"{number}")
    
    
def edit(request,number):
    
    return HttpResponse(f"{number}")
    
    
def distroy(request,number):
    return redirect("/blog")

def jresponse(request):
    return JsonResponse({"title":"my first blog","content":"hi im learning django "})
 
