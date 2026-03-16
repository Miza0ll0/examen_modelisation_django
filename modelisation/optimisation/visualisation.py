"""
Visualisation des résultats : graphiques, tableaux, export.
"""
import matplotlib.pyplot as plt
import os
import numpy as np
import pandas as pd
from fpdf import FPDF

def generer_graphique_flux(solution, centres, regions, chemin_fichier):
    """
    Génère un graphique matplotlib de la répartition des flux et l'enregistre dans un fichier image.
    Les valeurs sont affichées horizontalement pour une meilleure lisibilité.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    bar_width = 0.2
    index = np.arange(len(regions))
    for i, centre in enumerate(centres):
        flux = [solution[region][centre] for region in regions]
        ax.bar(index + i * bar_width, flux, bar_width, label=centre)
    ax.set_xlabel('Régions')
    ax.set_ylabel('Nombre de requêtes')
    ax.set_title('Répartition des flux par centre')
    ax.set_xticks(index + bar_width)
    ax.set_xticklabels(regions)
    ax.legend(title='Centres')
    plt.tight_layout()
    plt.savefig(chemin_fichier)
    plt.close(fig)

def afficher_repartition_flux(solution):
    # À compléter : matplotlib ou pandas pour afficher les flux
    pass

def afficher_utilisation_capacites(solution):
    # À compléter : graphique d'utilisation des centres
    pass

def exporter_solution_csv(solution, cout_total, chemin_fichier):
    """Exporte la solution optimale et le coût total en CSV."""
    df = pd.DataFrame(solution).T
    df.to_csv(chemin_fichier, sep=';', encoding='utf-8')
    with open(chemin_fichier, 'a', encoding='utf-8') as f:
        f.write(f"\nCoût total optimal;{cout_total}\n")

def exporter_solution_pdf(solution, cout_total, chemin_fichier):
    """Exporte la solution optimale et le coût total en PDF."""
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, 'Solution optimale', ln=1, align='C')
    pdf.set_font('Arial', '', 12)
    # Tableau
    centres = list(next(iter(solution.values())).keys())
    pdf.cell(40, 10, 'Région', 1)
    for centre in centres:
        pdf.cell(30, 10, centre, 1)
    pdf.ln()
    for region, centres_dict in solution.items():
        pdf.cell(40, 10, region, 1)
        for centre in centres:
            pdf.cell(30, 10, str(centres_dict[centre]), 1)
        pdf.ln()
    pdf.ln(5)
    pdf.cell(0, 10, f'Coût total optimal : {cout_total}', ln=1)
    pdf.output(chemin_fichier)

def generer_graphique_capacites(solution, capacites, centres, regions, chemin_fichier):
    """
    Génère un graphique matplotlib de l'utilisation des capacités des centres.
    """
    import matplotlib.pyplot as plt
    import numpy as np
    utilisation = []
    for centre in centres:
        total = sum(solution[region][centre] for region in regions)
        utilisation.append(total)
    capacites_list = [capacites[centre] for centre in centres]
    fig, ax = plt.subplots(figsize=(7, 4))
    index = np.arange(len(centres))
    bar1 = ax.bar(index, utilisation, 0.4, label='Utilisation')
    bar2 = ax.bar(index, capacites_list, 0.4, alpha=0.3, label='Capacité max')
    ax.set_xticks(index)
    ax.set_xticklabels(centres)
    ax.set_ylabel('Nombre de requêtes')
    ax.set_title("Utilisation des capacités des centres")
    ax.legend()
    plt.tight_layout()
    plt.savefig(chemin_fichier)
    plt.close(fig)
