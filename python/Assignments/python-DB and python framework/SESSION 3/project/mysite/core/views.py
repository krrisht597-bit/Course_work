from django.shortcuts import render


def home(request):
    return render(request, 'home.html')


def explore(request):
    return render(request, 'explore.html')


def profile(request):
    return render(request, 'profile.html')
