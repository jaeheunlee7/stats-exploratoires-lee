"""Construit les schémas de contexte utilisés par le notebook et le README.

Sorties (dans figures/contexte/) :
    effet_de_serre.png   le mécanisme physique : rayonnement solaire, infrarouge, gaz à effet de serre
    combustion.png       pourquoi brûler du carbone produit du CO2, et pourquoi le charbon émet plus que le gaz
    frise_historique.png deux siècles de science du climat et trente ans de diplomatie climatique
    kaya.png             l'identité de Kaya : les quatre leviers des émissions, reliés aux colonnes du jeu

Tous les schémas sont dessinés ici avec matplotlib : aucune image extérieure.
Lancer depuis la racine du dépôt :  python scripts/make_context_figures.py
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch, Rectangle

RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "figures" / "contexte"
SORTIE.mkdir(parents=True, exist_ok=True)

INK, INK_2, GRIS = "#191919", "#666666", "#bdbdbd"
SOLEIL, INFRAROUGE, CO2_BLEU = "#f2a900", "#d1495b", "#3b6ea8"
CHARBON, PETROLE, GAZ = "#4d4d4d", "#8c5a2b", "#5aa9e6"

plt.rcParams.update({"font.size": 10, "text.color": INK, "savefig.dpi": 150, "savefig.bbox": "tight"})


def sans_axes(ax):
    """Retire axes, graduations et cadre : le schéma occupe toute la zone."""
    ax.set_xticks([]), ax.set_yticks([])
    for cote in ax.spines.values():
        cote.set_visible(False)


def fleche(ax, depart, arrivee, couleur, largeur=2.5, style="-|>", ls="-", rad=0.0):
    """Trace une flèche droite ou courbe entre deux points (coordonnées des données)."""
    ax.add_patch(FancyArrowPatch(depart, arrivee, arrowstyle=style, mutation_scale=18,
                                 color=couleur, lw=largeur, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}"))


def onde(ax, x0, y0, x1, y1, couleur, n=6, amplitude=0.12):
    """Flèche ondulée : le rayonnement infrarouge, de grande longueur d'onde."""
    t = np.linspace(0, 1, 200)
    x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
    longueur = np.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / longueur, (x1 - x0) / longueur          # direction perpendiculaire
    ondulation = amplitude * np.sin(2 * np.pi * n * t) * (t < 0.88)
    ax.plot(x + nx * ondulation, y + ny * ondulation, color=couleur, lw=2.2)
    fleche(ax, (x[-12], y[-12]), (x1, y1), couleur, largeur=2.2)


def molecule_co2(ax, x, y, r=0.16):
    """Une molécule de CO2 : un carbone (gris) entre deux oxygènes (rouges)."""
    for dx, couleur, rayon in [(-1.6 * r, "#e4572e", r * 0.9), (0, "#555555", r), (1.6 * r, "#e4572e", r * 0.9)]:
        ax.add_patch(Circle((x + dx, y), rayon, facecolor=couleur, edgecolor="white", lw=1, zorder=5))


# ---------------------------------------------------------------------------
# 1. L'effet de serre
# ---------------------------------------------------------------------------
def effet_de_serre():
    fig, ax = plt.subplots(figsize=(13, 6.6))
    ax.set_xlim(0, 13), ax.set_ylim(0, 6.6)
    sans_axes(ax)

    # Espace, atmosphère, sol
    ax.add_patch(Rectangle((0, 0), 13, 6.6, facecolor="#f5f7fb", zorder=0))
    ax.add_patch(Rectangle((0, 1.2), 13, 2.6, facecolor="#dbe9f6", alpha=0.8, zorder=1))
    ax.add_patch(Rectangle((0, 0), 13, 1.2, facecolor="#c9b99a", zorder=1))
    ax.text(12.85, 3.62, "Atmosphère : vapeur d'eau, CO₂, méthane…", ha="right", fontsize=10, color=CO2_BLEU,
            fontweight="bold")
    ax.text(12.85, 0.5, "Surface de la Terre (sol et océans)", ha="right", fontsize=10, color="#5b4a2e",
            fontweight="bold")

    # Soleil
    ax.add_patch(Circle((1.0, 5.75), 0.55, facecolor=SOLEIL, edgecolor="none", zorder=3))
    ax.text(1.0, 4.95, "Soleil", ha="center", fontsize=10, fontweight="bold")

    # 1. Lumière solaire entrante (courte longueur d'onde), dont une partie est réfléchie
    fleche(ax, (1.7, 5.5), (3.6, 1.25), SOLEIL, largeur=4)
    ax.text(0.2, 4.35, "① Lumière du Soleil\n(visible, courte\nlongueur d'onde)", fontsize=9.5, ha="left", va="top",
            color="#8a6100")
    fleche(ax, (3.6, 1.25), (5.0, 5.4), SOLEIL, largeur=1.8, ls="--")
    ax.text(4.55, 5.55, "≈ 30 % renvoyés vers l'espace\n(nuages, glace, sol clair)", fontsize=9, ha="left",
            color="#8a6100")

    # 2. Le sol chauffé émet de l'infrarouge
    onde(ax, 6.6, 1.25, 6.6, 3.15, INFRAROUGE)
    ax.text(6.35, 1.55, "② Le sol chauffé émet\nde l'infrarouge (chaleur)", fontsize=9.5, color=INFRAROUGE, ha="right")

    # 3. Les gaz à effet de serre absorbent et réémettent dans toutes les directions
    for (x, y) in [(8.6, 2.6), (9.6, 3.2), (10.6, 2.4), (7.5, 3.4), (11.6, 3.0)]:
        molecule_co2(ax, x, y)
    onde(ax, 9.6, 3.0, 9.6, 5.6, INFRAROUGE, n=5)
    onde(ax, 9.9, 2.9, 10.6, 1.3, INFRAROUGE, n=4, amplitude=0.1)
    onde(ax, 9.3, 2.9, 8.6, 1.3, INFRAROUGE, n=4, amplitude=0.1)
    ax.text(9.85, 5.15, "une partie s'échappe\nvers l'espace", fontsize=9, color=INFRAROUGE)
    ax.text(10.9, 1.45, "③ une partie revient vers\nle sol : il se réchauffe", fontsize=9.5, color=INFRAROUGE)

    # Encadré chiffré
    boite = FancyBboxPatch((0.3, 1.55), 2.2, 1.0, boxstyle="round,pad=0.08", facecolor="white",
                           edgecolor=GRIS, zorder=4)
    ax.add_patch(boite)
    ax.text(1.4, 2.25, "Sans effet de serre : ≈ −18 °C", ha="center", fontsize=9, zorder=5)
    ax.text(1.4, 1.85, "Avec : ≈ +15 °C en moyenne", ha="center", fontsize=9, zorder=5, fontweight="bold")

    ax.set_title("L'effet de serre : le CO₂ ne bloque pas la lumière du Soleil, il retient la chaleur que la Terre "
                 "renvoie", loc="left", fontsize=13, fontweight="bold")
    fig.text(0.125, 0.06, "Plus il y a de CO₂, plus la part d'infrarouge renvoyée vers le sol augmente : "
             "la température d'équilibre monte. Schéma simplifié, proportions non respectées.",
             fontsize=9, color=INK_2)
    fig.savefig(SORTIE / "effet_de_serre.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 2. Combustion : du carbone au CO2
# ---------------------------------------------------------------------------
def combustion():
    fig, (ax_eq, ax_fe) = plt.subplots(1, 2, figsize=(14, 5.2), gridspec_kw={"width_ratios": [1.15, 1]})

    # Gauche : l'équation chimique, avec les masses
    ax_eq.set_xlim(0, 10), ax_eq.set_ylim(0, 6)
    sans_axes(ax_eq)
    ax_eq.add_patch(Circle((1.2, 3.6), 0.55, facecolor="#555555"))
    ax_eq.text(1.2, 3.6, "C", ha="center", va="center", color="white", fontsize=16, fontweight="bold")
    ax_eq.text(2.4, 3.6, "+", ha="center", va="center", fontsize=22)
    for dx in (-0.48, 0.48):
        ax_eq.add_patch(Circle((3.9 + dx, 3.6), 0.48, facecolor="#e4572e"))
        ax_eq.text(3.9 + dx, 3.6, "O", ha="center", va="center", color="white", fontsize=14, fontweight="bold")
    fleche(ax_eq, (5.0, 3.6), (6.1, 3.6), INK, largeur=2.5)
    ax_eq.text(5.55, 4.0, "combustion", ha="center", fontsize=9, color=INK_2)
    for dx, lettre, couleur, r in [(-0.95, "O", "#e4572e", 0.48), (0, "C", "#555555", 0.55),
                                   (0.95, "O", "#e4572e", 0.48)]:
        ax_eq.add_patch(Circle((7.9 + dx, 3.6), r, facecolor=couleur))
        ax_eq.text(7.9 + dx, 3.6, lettre, ha="center", va="center", color="white", fontsize=14, fontweight="bold")
    for x, nom, masse in [(1.2, "carbone", "12 g"), (3.9, "dioxygène (air)", "32 g"),
                          (7.9, "dioxyde de carbone", "44 g")]:
        ax_eq.text(x, 2.65, nom, ha="center", fontsize=10)
        ax_eq.text(x, 2.2, masse, ha="center", fontsize=12, fontweight="bold")
    ax_eq.text(0.2, 1.05, "Le CO₂ pèse 44/12 ≈ 3,67 fois le carbone qu'il contient :\n"
               "brûler 1 tonne de carbone rejette 3,67 tonnes de CO₂,\n"
               "car l'oxygène vient de l'air.", fontsize=10.5, va="center")
    ax_eq.set_title("① Brûler un combustible fossile, c'est oxyder son carbone", loc="left", fontweight="bold",
                    fontsize=12)

    # Droite : facteurs d'émission par unité d'énergie (valeurs par défaut du GIEC, 2006)
    combustibles = ["Gaz naturel", "Pétrole brut", "Charbon (houille)"]
    facteurs = [0.202, 0.264, 0.341]      # kg CO2 par kWh d'énergie primaire (56,1 ; 73,3 ; 94,6 t CO2/TJ)
    couleurs = [GAZ, PETROLE, CHARBON]
    barres = ax_fe.barh(combustibles, facteurs, color=couleurs, height=0.55)
    ax_fe.bar_label(barres, labels=[f"{f:.2f} kg CO₂ / kWh".replace(".", ",") for f in facteurs], padding=6, fontsize=10)
    ax_fe.set_xlim(0, 0.46)
    ax_fe.xaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    ax_fe.set_xlabel("CO₂ émis pour produire 1 kWh de chaleur (kg)")
    for cote in ("top", "right"):
        ax_fe.spines[cote].set_visible(False)
    ax_fe.set_title("② À énergie égale, le charbon émet 1,7 fois plus que le gaz", loc="left",
                    fontweight="bold", fontsize=12)
    ax_fe.text(0, -0.24, "Le gaz (CH₄) apporte une grande partie de son énergie par l'hydrogène, qui brûle en eau ;\n"
               "le charbon est presque du carbone pur. Source : facteurs par défaut du GIEC (2006), vol. 2, chap. 1.",
               transform=ax_fe.transAxes, fontsize=8.5, color=INK_2, va="top")
    fig.tight_layout()
    fig.savefig(SORTIE / "combustion.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 3. Frise historique : science du climat et diplomatie
# ---------------------------------------------------------------------------
SCIENCE = [  # année, titre, détail
    (1824, "Fourier", "l'atmosphère retient\nla chaleur comme une vitre"),
    (1859, "Tyndall", "mesure l'absorption de\nl'infrarouge par le CO₂"),
    (1896, "Arrhenius", "premier calcul : doubler\nle CO₂ réchauffe la Terre"),
    (1938, "Callendar", "relie le réchauffement\nobservé au CO₂"),
    (1958, "Keeling", "mesures continues du CO₂\nà Mauna Loa (≈ 315 ppm)"),
]
DIPLOMATIE = [
    (1988, "Création du GIEC", ""),
    (1990, "1ᵉʳ rapport du GIEC", "année de référence\nde Kyoto"),
    (1992, "Sommet de Rio", "convention climat\n(CCNUCC)"),
    (1997, "Protocole de Kyoto", "−5 % pour les pays\nindustrialisés"),
    (2009, "Copenhague", "COP15, sans accord\ncontraignant"),
    (2015, "Accord de Paris", "« bien en dessous\nde 2 °C »"),
    (2020, "Covid-19", "les émissions\nchutent"),
]


def frise_historique():
    fig, (ax_s, ax_d) = plt.subplots(2, 1, figsize=(15, 7.2), gridspec_kw={"height_ratios": [1, 1.15]})

    # Haut : deux siècles de science, sur une échelle de temps linéaire
    ax_s.set_xlim(1810, 2030), ax_s.set_ylim(-1.6, 1.6)
    sans_axes(ax_s)
    ax_s.axhline(0, color=GRIS, lw=2, zorder=1)
    ax_s.axvspan(1990, 2024, color="#fde8c8", zorder=0)
    ax_s.text(2007, 1.35, "période couverte\npar le jeu de données", ha="center", fontsize=9, color="#a0620a",
              va="top")
    for k, (annee, titre, detail) in enumerate(SCIENCE):
        haut = k % 2 == 0
        y = 0.35 if haut else -0.35
        ax_s.plot([annee, annee], [0, y * 1.4], color=CO2_BLEU, lw=1.2)
        ax_s.scatter([annee], [0], s=60, color=CO2_BLEU, zorder=3)
        ax_s.text(annee, y * 1.6, f"{annee} · {titre}\n{detail}", ha="center", va="bottom" if haut else "top",
                  fontsize=9)
    for annee in range(1825, 2030, 25):
        ax_s.text(annee, -0.08, str(annee), ha="center", va="top", fontsize=8, color=INK_2)
    ax_s.set_title("① Deux siècles de science : on sait depuis le XIXᵉ siècle que le CO₂ retient la chaleur",
                   loc="left", fontweight="bold", fontsize=12)

    # Bas : trente ans de diplomatie, zoom sur 1985-2025, avec la concentration de CO2
    ax_d.set_xlim(1985, 2026), ax_d.set_ylim(-1.9, 1.7)
    sans_axes(ax_d)
    ax_d.axhline(0, color=GRIS, lw=2, zorder=1)
    for k, (annee, titre, detail) in enumerate(DIPLOMATIE):
        haut = k % 2 == 0
        y = 0.3 if haut else -0.3
        ax_d.plot([annee, annee], [0, y * 1.5], color="#2a9d8f", lw=1.2)
        ax_d.scatter([annee], [0], s=60, color="#2a9d8f", zorder=3)
        texte = f"{annee} · {titre}" + (f"\n{detail}" if detail else "")
        ax_d.text(annee, y * 1.7, texte, ha="center", va="bottom" if haut else "top", fontsize=9)
    for annee in range(1985, 2030, 5):
        ax_d.text(annee, -0.07, str(annee), ha="center", va="top", fontsize=8, color=INK_2)
    # Concentration atmosphérique moyenne (NOAA, Mauna Loa) : quelques repères
    ppm = [(1990, 354), (2000, 369), (2010, 390), (2020, 414), (2024, 425)]
    for annee, valeur in ppm:
        ax_d.text(annee, 1.55, f"{valeur} ppm", ha="center", fontsize=9, color="#a0620a", fontweight="bold")
    ax_d.text(1985.2, 1.55, "CO₂ dans l'air :", fontsize=9, color="#a0620a", va="center")
    ax_d.set_title("② Trente ans de diplomatie climatique… pendant lesquels la concentration de CO₂ a continué "
                   "de monter (280 ppm avant 1850)", loc="left", fontweight="bold", fontsize=12)
    fig.tight_layout(h_pad=2.5)
    fig.savefig(SORTIE / "frise_historique.png")
    plt.close(fig)


# ---------------------------------------------------------------------------
# 4. L'identité de Kaya
# ---------------------------------------------------------------------------
def kaya():
    fig, ax = plt.subplots(figsize=(15, 5.4))
    ax.set_xlim(0, 15), ax.set_ylim(0, 5.4)
    sans_axes(ax)
    termes = [  # x, titre, formule, colonne du jeu, levier, couleur
        (1.1, "CO₂", "émissions\ntotales", "co2_mt", "ce qu'on veut\nexpliquer", "#d1495b"),
        (4.0, "Population", "habitants", "population", "démographie", "#6c757d"),
        (6.75, "PIB\n÷ population", "richesse par\nhabitant", "pib / population", "niveau de vie", "#2a9d8f"),
        (9.5, "Énergie\n÷ PIB", "intensité\nénergétique", "energie_par_habitant_kwh\n× population ÷ pib",
         "efficacité,\nstructure économique", "#e9c46a"),
        (12.55, "CO₂\n÷ énergie", "contenu carbone\nde l'énergie", "co2_mt ÷ énergie", "mix énergétique :\ncharbon, gaz,\nnucléaire, renouvelables",
         "#3b6ea8"),
    ]
    for k, (x, titre, sens, colonne, levier, couleur) in enumerate(termes):
        ax.add_patch(FancyBboxPatch((x - 1.0, 2.55), 2.0, 1.75, boxstyle="round,pad=0.06",
                                    facecolor=couleur, edgecolor="none", alpha=0.9))
        ax.text(x, 3.75, titre, ha="center", va="center", fontsize=12.5, fontweight="bold", color="white")
        ax.text(x, 2.95, sens, ha="center", va="center", fontsize=9, color="white")
        ax.text(x, 2.2, colonne, ha="center", va="top", fontsize=8.5, family="monospace", color=INK)
        ax.text(x, 1.05, levier, ha="center", va="top", fontsize=9.5, color=INK_2, style="italic")
        if k < len(termes) - 1:
            signe = "=" if k == 0 else "×"
            ax.text((x + termes[k + 1][0]) / 2 + (0.15 if k == 0 else 0), 3.42, signe, ha="center", va="center",
                    fontsize=26, fontweight="bold")
    ax.set_title("L'identité de Kaya (1990) : les émissions d'un pays sont le produit de quatre facteurs",
                 loc="left", fontweight="bold", fontsize=13)
    ax.text(0, 4.85, "Les fractions se simplifient : c'est une identité, toujours vraie. Elle ne dit pas ce qui cause "
            "quoi, mais elle dit quels leviers peuvent faire baisser les émissions.\n"
            "Sous chaque case : la ou les colonnes du jeu qui la mesurent, puis (en italique) le levier qu'elle "
            "représente.", fontsize=10, color=INK_2, va="center")
    fig.savefig(SORTIE / "kaya.png")
    plt.close(fig)


if __name__ == "__main__":
    effet_de_serre()
    combustion()
    frise_historique()
    kaya()
    print("Schémas écrits dans", SORTIE)
