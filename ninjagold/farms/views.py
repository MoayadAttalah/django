from django.shortcuts import render,redirect
from datetime import datetime
from django.http import HttpResponse
import random


now = datetime.now()
formatted_time = now.strftime("%d-%m-%Y %H:%M:%S")

def index(request):
    if "gold" not in request.session:
        request.session["gold"]=0
    if "color" not in request.session:
            request.session["color"]=""
    if "value" not in request.session:
            request.session["value"]=0 
    request.session["time"]= formatted_time              
    return render(request,"farms/index.html")


def process(request):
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
        request.session["color"]="red"
    if x>0 :
        request.session["color"]="green"
        
    request.session["value"]=x
    return redirect("/")

def restart(request):
    request.session.clear()
    return redirect("/")
    
    