from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Shreyas Iyer is a Captain of Pbks</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Marcus Stonis is a Vicecaptain of Pbks</h1>')