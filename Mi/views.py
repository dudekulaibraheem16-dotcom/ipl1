from django.shortcuts import render
from django.http import HttpResponse
def Captain(request):
    return HttpResponse('<h1>Hardik Pandya is a Captain of Mi</h1>')
def Vicecaptain(request):
    return HttpResponse('<h1>Surya Kumar Yadav is a Vice captain of Mi</h1>')

