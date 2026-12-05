
from django.urls import path
from website.views import *

urlpatterns = [
    path('<str:name>',greet,name='greet'),
    path('', index_view),
    path('about/', about_view),
    path('contact/',contact_view),


    #path('url address ','view',name)
]
