from django.contrib import admin
from .models import Formation, Module, Chapter


class ChapterInline(admin.StackedInline):
    """
    Permet d'éditer les chapitres directement depuis la page d'un module.
    """
    model = Chapter # Modèle lié
    extra = 1 # Nombre de formulaires vides à afficher par défaut

class ModuleInline(admin.StackedInline):
    """
    Permet d'éditer les modules directement depuis la page d'une formation.
    """
    model = Module # Modèle lié
    extra = 1 # Nombre de formulaires vides à afficher par défaut

class ModuleAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration pour les modules.
    """
    inlines = [ChapterInline] # Affiche les chapitres liés
    list_display = ['title', 'formation', 'order'] # Colonnes affichées dans la liste
    list_filter = ['formation'] # Filtres disponibles sur la droite

class FormationAdmin(admin.ModelAdmin):
    """
    Configuration de l'interface d'administration pour les formations.
    """
    inlines = [ModuleInline] # Affiche les modules liés
    list_display = ['title','description', 'time', 'level'] # Colonnes affichées
    search_fields = ['title', 'level','time'] # Barre de recherche
    list_filter = ['level','time'] # Filtres

# Enregistrement des modèles dans l'admin
admin.site.register(Formation, FormationAdmin)
admin.site.register(Module, ModuleAdmin)
admin.site.register(Chapter)