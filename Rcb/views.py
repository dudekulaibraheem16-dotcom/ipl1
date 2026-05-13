from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Rajat Patidar is a Captain of Rcb</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Jitesh Sharma is a Vice captain of Rcb</h1>')

