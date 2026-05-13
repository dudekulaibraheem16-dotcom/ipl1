from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Subhman Gill is a Captain of Gt</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Jos Buttler is a Vicecaptain of Gt</h1>')