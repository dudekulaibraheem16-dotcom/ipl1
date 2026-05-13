from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Pat cummins is a Captain of Srh</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Ishan Kishan is a Vice captain of Srh</h1>')
