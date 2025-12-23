from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def food(request):
    return render(request,'food.html')

def food1(request):
    return HttpResponse('<center><h1>SWIGGY</h1><center>')
