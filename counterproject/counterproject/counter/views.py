from django.shortcuts import render,redirect

# Create your views here.

def index(request):
    if "counter" not in request.session:
        request.session["counter"]=0
    else:
        request.session["counter"]+=1
    
    
    return render(request,"index.html")



def reset(request):
    request.session.clear()
    
    return redirect("/")

def incrementby2(request):
    request.session["counter"]+=1
    return redirect("/")
    


def increment_from_form(request) :
    
    number= 0 if request.POST.get("num"," ")=="" else int(request.POST.get("num"," "))
    
    request.session["counter"]+=(number-1)
    return redirect("/")

       