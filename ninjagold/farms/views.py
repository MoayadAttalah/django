from django.shortcuts import render,redirect
from datetime import datetime
from django.http import HttpResponse
import random




def index(request):
    if "gold" not in request.session:
        request.session["gold"]=0
    
            
    if "activity" not in request.session:
        request.session["activity"]=[] 
          
              
                 
    return render(request,"farms/index.html")


def process(request):
    now = datetime.now()
    formatted_time = now.strftime("%d-%m-%Y %H:%M:%S")
    
    value=request.POST.get("place","")
    if value not in ["Farm","Cave","House","Casino"]:
        return HttpResponse("you are digging from a wrong place")
    if value =="Farm":
        x=random.randint(10,20)
    elif value=="Cave":
        x=random.randint(5,10)
    elif value=="House":
            x=random.randint(2,5)
    else:
        x=random.randint(-50,50)    
    request.session["gold"]+=x
    if x<0:
        color="red"
        message=f"you have lost {x} at {formatted_time} "
    if x>=0 :
        color="green"
        message=f"you have earned {x} at {formatted_time} "
        
    request.session["activity"]=[{"color":color,"message":message}] +  request.session["activity"]
    
    return redirect("/")

   

def restart(request):
    request.session.clear()
    return redirect("/")
    
    