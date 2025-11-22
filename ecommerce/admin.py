from django.contrib import admin
from .models import *

# Register your models here.

admin.site.register(Categorie)
admin.site.register(Produit)
admin.site.register(Client)
admin.site.register(Commande)
admin.site.register(Paiement)
