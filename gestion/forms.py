from django import forms
from .models import Produit
from django_summernote.widgets import SummernoteWidget 
from .models import Vente

class VenteForm(forms.ModelForm):
    class Meta:
        model = Vente
        fields = ['produit', 'quantite']


class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'description', 'prix', 'quantite_stock']
        widgets = {
            'description': SummernoteWidget(),
        } 