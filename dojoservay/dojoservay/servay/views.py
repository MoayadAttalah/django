from django.shortcuts import render

def index(request):
    
    return render(request,'servay/form.html')


def result(request):
    if request.method=="POST":
        username=request.POST.get("username","")
        location=request.POST.get("location","")
        lang=request.POST.get("lang","")
        Comments=request.POST.get("Comments","")
        
        
        
        
        
        return render(request,"servay/result.html",{"username":username,"location":location,"lang":lang,"comments":Comments})
    
    
    
    
    
    
    
    
    