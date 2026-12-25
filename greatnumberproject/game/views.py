from django.shortcuts import render ,redirect
import random
# Create your views here.
def index(request):
    if "random_num" not in request.session:
        request.session["random_num"]=random.randint(0,100)
        
    from_user=int(request.POST.get("guess",0))
    print(request.session["random_num"])
    print(from_user)
    
    if from_user==request.session["random_num"]:
        x=0
    elif from_user>request.session["random_num"]:
        x=1
    else:
          x=-1
          
    print(x)        
    
    print(request.method)
    
    
    return render(request,"game/index.html",{"state":x})



def play_agin(request):
    request.session.clear()
    return redirect("/")