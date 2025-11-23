from django.urls import path
from . import views

# Liste des motifs d'URL pour l'application 'train'
urlpatterns = [
    # Page d'accueil (racine du site)
    path('', views.index, name='index'),
    
    # Page listant toutes les formations
    path('formations/', views.formation, name='formation'),
    
    # Page des tarifs
    path('pricing/', views.pricing, name='pricing'),
    
    # Page de détail d'un chapitre (utilise l'ID du chapitre : pk)
    path('chapter/<int:pk>/', views.ChapterDetailView.as_view(), name='chapter'),

    # Page d'inscription (utilise une vue basée sur une classe)
    path('account/register/', views.RegisterView.as_view(), name='register'),
    
    # Page de détail d'une formation (utilise l'ID de la formation : pk)
    path('formation/<int:pk>/', views.FormationDetailView.as_view(), name='detail'),
]