"""
Programmation linéaire et résolution du problème logistique avec PuLP.
Intègre les contraintes avancées du sujet d'examen.
"""
import pulp

def resoudre_optimisation(demandes, capacites, couts, contraintes=None):
    """
    Résout le problème d'affectation des requêtes aux centres pour minimiser le coût total.
    Retourne la solution optimale et le coût total.
    Paramètres :
        demandes : dict région -> demande
        capacites : dict centre -> capacité
        couts : dict centre -> dict région -> coût
        contraintes : dict d'options pour activer des contraintes avancées
    """
    regions = list(demandes.keys())
    centres = list(capacites.keys())
    contraintes = contraintes or {}
    # Création du problème
    prob = pulp.LpProblem("OptimisationLogistique", pulp.LpMinimize)
    # Variables de décision : xij = nb de requêtes de Ri traitées par Cj
    x = pulp.LpVariable.dicts("x", (regions, centres), lowBound=0, cat='Integer')
    # Fonction objectif : minimiser le coût total
    prob += pulp.lpSum([x[region][centre] * couts[centre][region] for region in regions for centre in centres])
    # Contraintes : toutes les requêtes de chaque région sont traitées
    for region in regions:
        prob += pulp.lpSum([x[region][centre] for centre in centres]) == demandes[region], f"Demande_{region}"
    # Contraintes : capacité maximale des centres
    for centre in centres:
        prob += pulp.lpSum([x[region][centre] for region in regions]) <= capacites[centre], f"Capacite_{centre}"
    # Contraintes avancées (exemples)
    # 1. Chaque région desservie par au moins 2 centres
    if contraintes.get('region_2_centres', False):
        for region in regions:
            prob += pulp.lpSum([pulp.lpSum([x[region][centre] >= 1 for centre in centres])]) >= 2, f"2Centres_{region}"
    # 2. Un centre ne peut pas traiter plus de 60% des requêtes d'une région
    if contraintes.get('max_60pourcent', False):
        for region in regions:
            for centre in centres:
                prob += x[region][centre] <= 0.6 * demandes[region], f"60pourcent_{region}_{centre}"
    # 3. C3 ne peut pas traiter R4
    if contraintes.get('c3_pas_r4', False) and 'C3' in centres and 'R4' in regions:
        prob += x['R4']['C3'] == 0, "C3_pas_R4"
    # 4. Indisponibilité temporaire d'un centre (ex: C2)
    indispo = contraintes.get('indispo', None)
    if indispo and indispo in centres:
        for region in regions:
            prob += x[region][indispo] == 0, f"Indispo_{indispo}_{region}"
    # Résolution
    prob.solve()
    # Extraction de la solution
    solution = {region: {centre: int(x[region][centre].varValue or 0) for centre in centres} for region in regions}
    cout_total = pulp.value(prob.objective)
    return solution, cout_total
