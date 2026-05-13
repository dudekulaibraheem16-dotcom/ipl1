from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Ajinkya Rahane  is a Captain of Kkr</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Rinku Singh is a Vicecaptain of Kkr</h1>')
