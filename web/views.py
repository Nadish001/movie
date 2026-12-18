from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from .models import *


# Create your views here.
def home(request):
    mov = Genres.objects.all()
    query = request.GET.get("q", "").strip()
    results = Movie.objects.none()

    if query:
        results = Movie.objects.filter(
            Q(name__icontains=query)
            | Q(des__icontains=query)
            | Q(genre__name__icontains=query)
        )

    return render(request, 'home.html', {
        'mov': mov,
        'query': query,
        'results': results,
    })


def genre_details(request,name):
    mov = Movie.objects.filter(genre=name)
    name = Genres.objects.get(name = name)
    return render(request, 'movie.html', {'mov': mov,'name':name})

def movie_details(request,mid):
    mov = Movie.objects.get(id = mid)
    return render(request,'movie_details.html',{'mov':mov})

  
