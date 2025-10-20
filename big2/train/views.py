from django.shortcuts import render
from .models import Formation
# Create your views here.
def index(request):
    return render(request, 'index.html')

def formation(request):
    formations = Formation.objects.all()
    context = {
        'formations': formations,
    }
    return render(request, 'formation.html', context)

def pricing(request):
    gratuit = 0
    premium = 19.73
    context = {
        'gratuit': gratuit,
        'premium': premium,
    }
    return render(request, 'pricing.html', context)

def register(request):
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')

