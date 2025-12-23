from django.urls import path
from food.views import *

urlpatterns = [
    path('food/',food,name='food'),
    path('food1/',food1,name='food1'),
]