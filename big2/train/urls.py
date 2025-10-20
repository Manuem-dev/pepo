from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('formation/', views.formation, name='formation'),
    path('pricing/', views.pricing, name='pricing'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    
]