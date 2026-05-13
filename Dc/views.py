from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Axar Patel is a Captain of Dc</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Kl Rahul is a Vicecaptain of Dc</h1>')