from django.shortcuts import render, get_object_or_404, redirect
from .models import Produit
from .forms import ProduitForm
from django.contrib.auth.decorators import login_required 
from.models import Vente
from .forms import VenteForm
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404
from django.db.models import Sum 

@login_required
def dashboard(request):
    total_produits = Produit.objects.count()
    total_ventes = Vente.objects.count()
    total_quantite = Vente.objects.aggregate(Sum('quantite'))['quantite__sum'] or 0

    produits_stock_bas = Produit.objects.filter(quantite_stock__lt=5)

    context = {
        'total_produits': total_produits,
        'total_ventes': total_ventes,
        'total_quantite': total_quantite,
        'produits_stock_bas': produits_stock_bas,
    }

    return render(request, 'dashboard.html', context)

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')  # redirige vers login
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})

def detail_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    return render(request, 'produits/detail.html', {'produit': produit})
from django.shortcuts import render, redirect

def signup(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    return render(request, 'registration/signup.html', {'form': form})


def liste_produits(request):
    produits = Produit.objects.all()
    return render(request, 'produits/liste.html', {'produits': produits})


@login_required
def ajouter_produit(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm()
    return render(request, 'produits/ajouter.html', {'form': form})



@login_required
def modifier_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            return redirect('liste_produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'produits/modifier.html', {'form': form})


@login_required 
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        return redirect('liste_produits')
    return render(request, 'produits/supprimer.html', {'produit': produit})




def liste_ventes(request):
    ventes = Vente.objects.all()
    return render(request, 'ventes/liste.html', {'ventes': ventes})


@login_required
def ajouter_vente(request):
    if request.method == 'POST':
        form = VenteForm(request.POST)
        if form.is_valid():
            vente = form.save(commit=False)
            vente.utilisateur = request.user  # important
            vente.save()

            # BONUS : Mettre à jour le stock du produit
            produit = vente.produit
            produit.quantite_stock -= vente.quantite
            produit.save()

            return redirect('liste_ventes')
    else:
        form = VenteForm()

    return render(request, 'ventes/ajouter.html', {'form': form})