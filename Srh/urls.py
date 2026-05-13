from django.urls import path
from Srh.views  import *
app_name='fire'
urlpatterns=[
    path('Captain/',Captain,name='Captain'),
    path('Vicecaptain/',Vicecaptain,name='Vicecaptain'),
]