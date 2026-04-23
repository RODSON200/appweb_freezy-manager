from django.urls import path
from . import views


urlpatterns = [
    path('', views.liste_produits, name='liste_produits'),
    path('ajouter/', views.ajouter_produit, name='ajouter_produit'),
    path('modifier/<int:pk>/', views.modifier_produit, name='modifier_produit'),
    path('supprimer/<int:pk>/', views.supprimer_produit, name='supprimer_produit'),
    path('ventes/', views.liste_ventes, name='liste_ventes'),
    path('ventes/ajouter/', views.ajouter_vente, name='ajouter_vente'),
    path('signup/', views.signup, name='signup'),
    path('produit/<int:pk>/', views.detail_produit, name='detail_produit'),
    path('register/', views.register, name='register'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
] 