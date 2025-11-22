from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class ProfilEtudiant(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    niveau_etude = models.CharField(max_length=50)
    specialite = models.CharField(max_length=100)
    bio = models.TextField()
    avatar = models.ImageField(upload_to='avatars/')
class GroupeEtude(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField()
    createur = models.ForeignKey(ProfilEtudiant, on_delete=models.CASCADE)
    date_creation = models.DateTimeField(auto_now_add=True)
    membres = models.ManyToManyField(ProfilEtudiant, related_name='groupes')
class Publication(models.Model):
    TYPE_PUBLICATION = [
        ('QUESTION', 'Question'),
        ('RESSOURCE', 'Ressource'),
        ('DISCUSSION', 'Discussion'),
    ]
    auteur = models.ForeignKey(ProfilEtudiant, on_delete=models.CASCADE)
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    type_publication = models.CharField(max_length=20, choices=TYPE_PUBLICATION)
    date_publication = models.DateTimeField(auto_now_add=True)
    groupe = models.ForeignKey(GroupeEtude, on_delete=models.CASCADE, null=True,
    blank=True)
class Commentaire(models.Model):
    publication = models.ForeignKey(Publication, on_delete=models.CASCADE)
    auteur = models.ForeignKey(ProfilEtudiant, on_delete=models.CASCADE)
    contenu = models.TextField()
    date_commentaire = models.DateTimeField(auto_now_add=True)
class MessagePrive(models.Model):
    expediteur = models.ForeignKey(ProfilEtudiant, on_delete=models.CASCADE, 
    related_name='messages_envoyes')
    destinataire = models.ForeignKey(ProfilEtudiant, on_delete=models.CASCADE, 
    related_name='messages_recus')
    contenu = models.TextField()
    date_envoi = models.DateTimeField(auto_now_add=True)
    lu = models.BooleanField(default=False)