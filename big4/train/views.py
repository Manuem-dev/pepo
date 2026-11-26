from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib import messages # Pour afficher des messages flash (succès, erreur, etc.)
from .models import Formation, Chapter 
from django.views.generic import CreateView, DetailView # Vues génériques basées sur des classes (CBV)
from .forms import CustomUserCreationForm # Formulaire de création d'utilisateur personnalisé
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

# Page d'accueil
def index(request):
    """
    Vue pour la page d'accueil.
    Affiche simplement le template index.html.
    """
    return render(request, 'index.html')
    

# Page des formations
def formation(request):
    """
    Vue pour lister toutes les formations.
    Récupère toutes les formations en base de données et les envoie au template.
    """
    formations = Formation.objects.all() # Récupère toutes les formations
    
    # Ajoute un message d'avertissement (exemple d'utilisation des messages)
    messages.warning(request, "Veuillez vous inscrire ou vous connecter pour accéder aux formations.")

    context = {
        'formations': formations,
    }
    return render(request, 'formation.html', context)

# Page de tarification
def pricing(request):
    """
    Vue pour la page de tarifs.
    Définit les prix et les passe au contexte du template.
    """
    messages.warning(request, "Veuillez vous inscrire ou vous connecter pour accéder aux formations.")
    
    gratuit = 0
    premium = 12.25
    context = {
        'gratuit': gratuit,
        'premium': premium,
    }
    return render(request, 'pricing.html', context)
    
# Gestion de l'inscription
class RegisterView(CreateView):
    """
    Vue basée sur une classe pour gérer l'inscription des utilisateurs.
    Utilise le formulaire de création d'utilisateur par défaut de Django (ou personnalisé ici).
    """
    form_class = CustomUserCreationForm # Le formulaire à utiliser
    template_name = 'registration/register.html' # Le template à afficher
    success_url = reverse_lazy('login') # Redirection après une inscription réussie (vers la page de connexion)
    
    def form_valid(self, form):
        """
        Méthode appelée lorsque le formulaire est valide.
        On enregistre l'utilisateur et on ajoute un message de succès.
        """
        user = form.save() # Sauvegarde l'utilisateur en base de données
        messages.success(self.request, "Votre compte a bien été créé ! Vous pouvez maintenant vous connecter.")
        response = super().form_valid(form) # Appelle la méthode parente pour finaliser le processus
        return response
    
#@login_required(login_url="login")
class FormationDetailView(LoginRequiredMixin,DetailView):
    """
    Vue de détail pour une formation spécifique.
    Django récupère automatiquement la formation grâce à l'ID (pk) passé dans l'URL.
    """
    
    
    
    model = Formation # Le modèle concerné
    template_name = 'formation_detail.html' # Le template à utiliser
    context_object_name = 'formation' # Le nom de la variable dans le template

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        formation = self.get_object()  # Accède à l'objet Formation 
        if formation.title == "Alibaba":
            context["premium"] = 36.73
        return context
    

class ChapterDetailView(DetailView):
    """
    Vue de détail pour un chapitre spécifique.
    Affiche le contenu d'un chapitre (vidéo, description, etc.).
    """
    model = Chapter
    template_name = 'chapter_detail.html'
    context_object_name = 'chapter'

    
    