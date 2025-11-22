from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Auteur(models.Model):
    nom = models.CharField(max_length=100)
    nationalite = models.CharField(max_length=50)
    date_naissance = models.DateField()

class Livre(models.Model):
    titre = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE)
    date_publication = models.DateField()
    exemplaires_disponibles = models.IntegerField(default=0)
    
class Membre(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_inscription = models.DateField(auto_now_add=True)
    cotisation_payee = models.BooleanField(default=False)
class Emprunt(models.Model):
    STATUT_CHOICES = [
        ('EN_COURS', 'En cours'),
        ('RETOURNE', 'Retourné'),
        ('RETARD', 'En retard'),
    ]
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE)
    membre = models.ForeignKey(Membre, on_delete=models.CASCADE)
    date_emprunt = models.DateField(auto_now_add=True)
    date_retour_prevue = models.DateField()
    date_retour_effective = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, 
default='EN_COURS')