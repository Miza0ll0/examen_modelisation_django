"""
Gestion des scénarios et analyse de sensibilité.
"""

import json
import os

def appliquer_scenario(demandes, capacites, couts, scenario):
    # Modifie les données selon le scénario choisi
    pass

def comparer_scenarios(resultats):
    # Compare les résultats de plusieurs scénarios
    pass

def sauvegarder_scenario(nom, demandes, capacites, couts, solution, cout_total, chemin):
    scenario = {
        'nom': nom,
        'demandes': demandes,
        'capacites': capacites,
        'couts': couts,
        'solution': solution,
        'cout_total': cout_total,
    }
    with open(chemin, 'w', encoding='utf-8') as f:
        json.dump(scenario, f, ensure_ascii=False, indent=2)

def charger_scenario(chemin):
    with open(chemin, 'r', encoding='utf-8') as f:
        return json.load(f)

def comparer_scenarios(scenarios):
    # Prend une liste de scénarios (dict) et retourne un tableau comparatif
    tableau = []
    for sc in scenarios:
        ligne = [sc['nom'], sc['cout_total']]
        tableau.append(ligne)
    return tableau
