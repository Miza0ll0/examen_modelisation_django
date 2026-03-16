from django import forms
from .data import REGIONS, CENTRES, DEMANDES, CAPACITES, COUTS

class ParametresForm(forms.Form):
    """
    Formulaire pour la saisie des paramètres du problème logistique.
    """
    # Champs pour les demandes par région
    for region in REGIONS:
        locals()[f'demande_{region}'] = forms.IntegerField(
            label=f"Demandes pour {region}", min_value=0, initial=DEMANDES[region]
        )
    # Champs pour les capacités par centre
    for centre in CENTRES:
        locals()[f'capacite_{centre}'] = forms.IntegerField(
            label=f"Capacité de {centre}", min_value=0, initial=CAPACITES[centre]
        )
    # Champs pour les coûts unitaires
    for centre in CENTRES:
        for region in REGIONS:
            locals()[f'cout_{centre}_{region}'] = forms.IntegerField(
                label=f"Coût {centre} → {region}", min_value=0, initial=COUTS[centre][region]
            )
    del region, centre
