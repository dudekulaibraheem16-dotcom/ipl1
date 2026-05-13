from django.urls import path
from Dc.views import *
app_name='Capitals'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vicecaptain/',Vicecaptain,name='Vicecaptain'),
]