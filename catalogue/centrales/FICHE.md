# Centrales électriques du monde

| | |
|---|---|
| Fichier | `catalogue/centrales/donnees.csv` |
| Source | [Global Power Plant Database, dépôt GitHub du World Resources Institute](https://github.com/wri/global-power-plant-database) |
| Producteur | World Resources Institute (WRI), avec Google, KTH et d'autres partenaires |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) : réutilisation libre en citant la source |
| Extraction | 15/12/2026 |
| Une ligne = | une centrale électrique |
| Taille | 34 936 lignes × 11 colonnes (3,0 Mo) |
| Niveau | Facile |

Base mondiale des centrales électriques : environ 35 000 centrales dans 167 pays, avec leur combustible principal, leur puissance installée et, pour une partie d'entre elles, leur production annuelle.

## Préparation déjà faite

- 11 colonnes gardées sur 36, renommées en français.
- Combustibles traduits en français.
- Région du monde ajoutée à partir du code pays (classement des Nations unies, jeu `datasets/country-codes`).

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `nom` | Nom de la centrale | texte |
| `pays` | Pays | nom en anglais |
| `code_pays` | Code du pays | code ISO à 3 lettres |
| `region` | Région du monde (Nations unies) | Afrique, Amériques, Asie, Europe, Océanie |
| `combustible` | Source d'énergie principale | Solaire, Hydraulique, Éolien, Gaz, Charbon… |
| `puissance_mw` | Puissance électrique installée | mégawatts (MW) |
| `annee_mise_en_service` | Année de mise en service ; pour une centrale construite en plusieurs tranches, moyenne des années pondérée par la puissance | année, parfois décimale |
| `latitude` | Latitude | degrés |
| `longitude` | Longitude | degrés |
| `production_2019_gwh` | Électricité produite en 2019, déclarée par l'exploitant ou une agence | gigawattheures (GWh) |
| `production_estimee_2017_gwh` | Électricité produite en 2017, estimée par un modèle du WRI | gigawattheures (GWh) |

## Points d'attention

- La production déclarée n'existe que pour quelques pays (États-Unis, Australie, Inde…) : beaucoup de valeurs manquantes, à expliquer avant de conclure.
- La puissance est très asymétrique : quelques centrales de plusieurs milliers de MW, des milliers de petites installations solaires.
- Le facteur de charge, production ÷ (puissance × 8,76), donne la part de l'année où la centrale tourne à pleine puissance : une variable à construire, comprise entre 0 et 1.
- L'année de mise en service manque pour la moitié des centrales.
- Base publiée en 2021 : les centrales récentes manquent.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- la taille des centrales selon le combustible
- l'âge du parc selon la région du monde
- le facteur de charge des centrales éoliennes, solaires et nucléaires

## Citer ce jeu de données

Global Energy Observatory, Google, KTH Royal Institute of Technology in Stockholm, Enipedia, World Resources Institute. *Global Power Plant Database*, 2021. https://github.com/wri/global-power-plant-database. Licence CC BY 4.0.
