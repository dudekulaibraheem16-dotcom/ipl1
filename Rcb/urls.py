from django.urls import path
from Rcb.views  import *
app_name='Red'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vicecaptain/',Vicecaptain,name='Vicecaptain'),
]