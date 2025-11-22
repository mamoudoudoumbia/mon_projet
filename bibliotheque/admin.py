from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Auteur)
admin.site.register(Livre)
admin.site.register(Membre)
admin.site.register(Emprunt)

