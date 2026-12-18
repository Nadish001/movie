from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
# from.views import 
urlpatterns=[
path('home',home,name="home"),
path('genre_details/<str:name>',genre_details,name='genre_details'),
path('movie_details/<int:mid>',movie_details,name='movie_details')
]
 
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
