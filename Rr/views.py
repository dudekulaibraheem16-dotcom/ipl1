from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Riyan Parag is a Captain of Rr</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Yashshavi Jaiswal is a Vicecaptain of Rr</h1>')