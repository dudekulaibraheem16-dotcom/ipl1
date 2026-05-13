from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Msd is a Captain of Csk</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Ruturaj Gaikwad is a vice captain of csk</h1> ')

