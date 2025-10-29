from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('formations/', views.formation, name='formation'),
    path('pricing/', views.pricing, name='pricing'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('account/register/', views.RegisterView.as_view(), name='register'),
    path('formation/<int:pk>/', views.FormationDetailView.as_view(), name='detail'),
    
]