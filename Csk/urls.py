from django.urls import path
from Csk.views import *
app_name='anything'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vicecaptain/',Vicecaptain,name='Vicecaptain'),
    
]