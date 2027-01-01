from django.shortcuts import render ,redirect
from .models import User
# Create your views here.
def index(request):
    db=User.objects.all()
    
    
    return render (request,"User/index.html",{"info":db})


def process(request):
    if request.method=="POST":
        first_name=request.POST.get("first_name")
        last_name=request.POST.get("last_name")
        email_address=request.POST.get("email")
        age=request.POST.get("age")
        User.objects.create(first_name=first_name,last_name=last_name,email_address=email_address,age=age)
    
    
    
    
    return redirect("/")

def delete(request):
    if request.method=="POST":
        pk=int(request.POST.get("object_to_delete"))
        print(pk)
        db=User.objects.all().get(pk=pk)
        db.delete()
    
    
    return redirect("/")