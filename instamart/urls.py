from django.urls import path
from instamart.views import *

urlpatterns = [
    path('instamart/',instamart,name='instamart'),
    path('instamart1/',instamart1,name='instamart1'),
]