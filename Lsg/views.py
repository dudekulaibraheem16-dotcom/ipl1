from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Rishab Pant is a Captain of Lsg</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Aiden Markram is a Vicecaptain of Lsg</h1>')
