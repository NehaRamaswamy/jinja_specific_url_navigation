from django.urls import path
from food.views import *

app_name='food'

urlpatterns=[
    path('Biriyani/',Biriyani,name='Biriyani'),
]
