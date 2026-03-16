from django.shortcuts import render
from .forms import ParametresForm
from .data import REGIONS, CENTRES
from .solver import resoudre_optimisation
from .visualisation import generer_graphique_flux, generer_graphique_capacites, exporter_solution_csv, exporter_solution_pdf
from .scenarios import sauvegarder_scenario, charger_scenario, comparer_scenarios
import tempfile
import os

# Liste de scénarios prédéfinis pour l'analyse de sensibilité
SCENARIOS = [
    ("base", "Situation initiale", {}, {}),
    ("plus20", "+20% requêtes", {r: int(v*1.2) for r, v in {**dict(zip(REGIONS, [1200, 900, 700, 600]))}.items()}, {}),
    ("moins25C2", "-25% capacité C2", {}, {"C2": int(1200*0.75)}),
    ("plus30C3", "+30% coûts C3", {}, {}, {"C3": {r: int(c*1.3) for r, c in {"R1": 6, "R2": 4, "R3": 5, "R4": 6}.items()}}),
    ("indispoC2", "C2 indisponible", {}, {}, {}, {"indispo": "C2"}),
]

# Vue principale de l'IHM
def index(request):
    solution = None
    cout_total = None
    erreur = None
    centres = CENTRES
    scenario_nom = request.GET.get('scenario', 'base')
    contraintes = {}
    graphique_url = None
    export_csv_url = None
    export_pdf_url = None
    graphique_capacites_url = None
    centres_satures = []
    historique = []
    # Appliquer le scénario sélectionné
    demandes = {region: 1200 if region == 'R1' else 900 if region == 'R2' else 700 if region == 'R3' else 600 for region in REGIONS}
    capacites = {centre: 1500 if centre == 'C1' else 1200 if centre == 'C2' else 1000 for centre in CENTRES}
    couts = {"C1": {"R1": 5, "R2": 6, "R3": 7, "R4": 8}, "C2": {"R1": 4, "R2": 5, "R3": 6, "R4": 7}, "C3": {"R1": 6, "R2": 4, "R3": 5, "R4": 6}}
    if scenario_nom == "plus20":
        demandes = {r: int(v*1.2) for r, v in demandes.items()}
    elif scenario_nom == "moins25C2":
        capacites["C2"] = int(capacites["C2"]*0.75)
    elif scenario_nom == "plus30C3":
        couts["C3"] = {r: int(c*1.3) for r, c in couts["C3"].items()}
    elif scenario_nom == "indispoC2":
        contraintes["indispo"] = "C2"
    if request.method == 'POST':
        form = ParametresForm(request.POST)
        if form.is_valid():
            demandes = {region: form.cleaned_data[f'demande_{region}'] for region in REGIONS}
            capacites = {centre: form.cleaned_data[f'capacite_{centre}'] for centre in CENTRES}
            couts = {centre: {region: form.cleaned_data[f'cout_{centre}_{region}'] for region in REGIONS} for centre in CENTRES}
            try:
                solution, cout_total = resoudre_optimisation(demandes, capacites, couts, contraintes)
                # Générer le graphique si solution trouvée
                if solution:
                    temp_dir = tempfile.gettempdir()
                    chemin_fichier = os.path.join(temp_dir, 'graphique_flux.png')
                    generer_graphique_flux(solution, centres, REGIONS, chemin_fichier)
                    graphique_url = '/static/graphique_flux.png'
                    # Copier le fichier dans static si besoin
                    static_dir = os.path.join(os.path.dirname(__file__), 'static')
                    if not os.path.exists(static_dir):
                        os.makedirs(static_dir)
                    import shutil
                    shutil.copy(chemin_fichier, os.path.join(static_dir, 'graphique_flux.png'))
                    # Export CSV
                    chemin_csv = os.path.join(static_dir, 'solution.csv')
                    exporter_solution_csv(solution, cout_total, chemin_csv)
                    export_csv_url = '/static/solution.csv'
                    # Export PDF
                    chemin_pdf = os.path.join(static_dir, 'solution.pdf')
                    exporter_solution_pdf(solution, cout_total, chemin_pdf)
                    export_pdf_url = '/static/solution.pdf'
                    # Graphique d'utilisation des capacités
                    chemin_capacites = os.path.join(temp_dir, 'graphique_capacites.png')
                    generer_graphique_capacites(solution, capacites, centres, REGIONS, chemin_capacites)
                    graphique_capacites_url = '/static/graphique_capacites.png'
                    shutil.copy(chemin_capacites, os.path.join(static_dir, 'graphique_capacites.png'))
                    # Sauvegarder le scénario
                    chemin_scenario = os.path.join(static_dir, f'scenario_{scenario_nom}.json')
                    sauvegarder_scenario(scenario_nom, demandes, capacites, couts, solution, cout_total, chemin_scenario)
                    historique.append({'nom': scenario_nom, 'cout_total': cout_total})
            except Exception as e:
                erreur = f"Erreur lors de la résolution : {e}"
        else:
            erreur = "Veuillez corriger les erreurs dans le formulaire."
    else:
        form = ParametresForm(initial={**{f'demande_{r}': demandes[r] for r in REGIONS}, **{f'capacite_{c}': capacites[c] for c in CENTRES}, **{f'cout_{c}_{r}': couts[c][r] for c in CENTRES for r in REGIONS}})
    if solution:
        for centre in centres:
            total = sum(solution[region][centre] for region in REGIONS)
            if total >= capacites[centre]:
                centres_satures.append(centre)
    return render(request, 'optimisation/index.html', {
        'form': form,
        'solution': solution,
        'cout_total': cout_total,
        'erreur': erreur,
        'centres': centres,
        'scenario_nom': scenario_nom,
        'scenarios': [
            ("base", "Situation initiale"),
            ("plus20", "+20% requêtes"),
            ("moins25C2", "-25% capacité C2"),
            ("plus30C3", "+30% coûts C3"),
            ("indispoC2", "C2 indisponible"),
        ],
        'graphique_url': graphique_url,
        'export_csv_url': export_csv_url,
        'export_pdf_url': export_pdf_url,
        'graphique_capacites_url': graphique_capacites_url,
        'demandes': demandes,
        'capacites': capacites,
        'couts': couts,
        'centres_satures': centres_satures,
        'historique': historique,
    })
