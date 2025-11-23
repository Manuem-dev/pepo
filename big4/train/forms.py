from django import forms
from django.contrib.auth.forms import UserCreationForm  
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# Formulaire de création d'utilisateur personnalisé
class CustomUserCreationForm(UserCreationForm):
    """
    Formulaire d'inscription personnalisé héritant de UserCreationForm.
    Ajoute des champs email et username avec des styles CSS spécifiques (Tailwind).
    """
    email = forms.EmailField(
        required=True,
        label="Adresse email",
        widget=forms.EmailInput(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            'placeholder': 'votre@email.com'
        }) 
    )
    
    username = forms.CharField(
        label="Nom d'utilisateur",
        widget=forms.TextInput(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            'placeholder': 'Choisissez un nom d\'utilisateur'  
        })
    )

    class Meta:
        model = User # Lien vers le modèle User de Django
        fields = ("username", "email", "password1", "password2")

    def clean_email(self): 
        """
        Validation personnalisée pour l'email.
        Vérifie si l'email existe déjà en base de données.
        """
        email = self.cleaned_data.get('email') # Récupère l'email du formulaire
        if User.objects.filter(email=email).exists(): # Vérifie l'existence
            raise ValidationError("Cette adresse email est déjà utilisée.")
        return email

    def clean_username(self):
        """
        Validation personnalisée pour le nom d'utilisateur.
        Vérifie si le nom d'utilisateur est déjà pris.
        """
        username = self.cleaned_data.get('username') # Récupère le username du formulaire
        if User.objects.filter(username=username).exists(): # Vérifie l'existence
            raise ValidationError("Ce nom d'utilisateur est déjà pris.")
        return username

    def save(self, commit=True):
        """
        Surcharge de la méthode save pour s'assurer que l'email est bien enregistré.
        """
        user = super().save(commit=False) # Crée l'objet user sans l'enregistrer tout de suite
        user.email = self.cleaned_data['email'] # Assigne l'email
        if commit:
            user.save() # Enregistre l'utilisateur si commit est True
        return user