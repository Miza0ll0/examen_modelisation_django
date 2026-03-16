"""
Couche données : gestion des entrées, validation, lecture/écriture de scénarios.
"""

# Exemple de structure de données initiales
REGIONS = ['R1', 'R2', 'R3', 'R4']
CENTRES = ['C1', 'C2', 'C3']

# Données par défaut
DEMANDES = {'R1': 1200, 'R2': 900, 'R3': 700, 'R4': 600}
CAPACITES = {'C1': 1500, 'C2': 1200, 'C3': 1000}
COUTS = {
    'C1': {'R1': 5, 'R2': 6, 'R3': 7, 'R4': 8},
    'C2': {'R1': 4, 'R2': 5, 'R3': 6, 'R4': 7},
    'C3': {'R1': 6, 'R2': 4, 'R3': 5, 'R4': 6},
}

def valider_donnees(demandes, capacites, couts):
    # À compléter : vérification des dimensions, valeurs négatives, etc.
    pass
