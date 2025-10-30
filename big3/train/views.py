from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Formation
from django.views.generic import CreateView,DetailView
from .forms import CustomUserCreationForm
# Create your views here.
def index(request):
    return render(request, 'index.html')
    

def formation(request):
    formations = Formation.objects.all()
    messages.warning(request, "Veuillez vous inscrire ou vous connecter pour accéder aux formations.")

    context = {
        'formations': formations,
    }
    return render(request, 'formation.html', context)

def pricing(request):
    messages.warning(request, "Veuillez vous inscrire ou vous connecter pour accéder aux formations.")
    
    gratuit = 0
    premium = 19.73
    context = {
        'gratuit': gratuit,
        'premium': premium,
    }
    return render(request, 'pricing.html', context)

def register(request):
    return render(request, 'register.html')

def login_view(request):
    return render(request, 'login.html')

class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')
    
    def form_valid(self, form):
        user = form.save()
        messages.success(self.request, "Votre compte a bien été créé ! Vous pouvez maintenant vous connecter.")
        response = super().form_valid(form)
        return response
    
class FormationDetailView(DetailView):
    model = Formation
    template_name = 'formation_detail.html'
    context_object_name = 'formation'