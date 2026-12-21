from django.shortcuts import render
from time import localtime, strftime
    
def index(request):
    context = {
        "time": strftime("%Y-%m-%d %I:%M %p", localtime())
    }
    return render(request,'index.html', context)