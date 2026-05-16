from django.shortcuts import render, HttpResponse

# Create your views here.

def index(request):
    context = {
        'movies': [ "gladiator", "the dark knight", "inception", "interstellar", "the prestige"] 
    }
    return render(request, 'movies/index.html', context)

def about(request):
    return render(request, 'movies/about.html')