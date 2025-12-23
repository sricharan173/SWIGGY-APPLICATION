from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def instamart(request):
    return render(request,'instamart.html')

def instamart1(request):
    return HttpResponse('<center><h1>INSTAMART</h1><center>')