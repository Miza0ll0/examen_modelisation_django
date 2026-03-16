"""
Modèles Django pour la persistance éventuelle des scénarios ou historiques.
"""
from django.db import models

# Exemple de modèle pour sauvegarder un scénario
class Scenario(models.Model):
    nom = models.CharField(max_length=100)
    date_creation = models.DateTimeField(auto_now_add=True)
    donnees = models.JSONField()
    resultat = models.JSONField(null=True, blank=True)

    def __str__(self):
        return self.nom
