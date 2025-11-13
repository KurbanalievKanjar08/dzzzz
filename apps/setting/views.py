from django.shortcuts import render
from .models import Settings

# Create your views here.

def index(request):
    settings = Settings.objects.first()
    return render(request, 'index.html', {'setting': settings})
