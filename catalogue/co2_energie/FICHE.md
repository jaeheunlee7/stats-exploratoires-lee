# Émissions de CO₂ et énergie par pays, 1990–2024

| | |
|---|---|
| Fichier | `catalogue/co2_energie/donnees.csv` |
| Source | [Our World in Data, dépôts GitHub co2-data et energy-data](https://github.com/owid/co2-data) |
| Producteur | Our World in Data, à partir du Global Carbon Budget, du Maddison Project, d'Ember et de l'Energy Institute |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) pour les données d'Our World in Data ; les données d'origine restent soumises aux conditions de leurs producteurs |
| Extraction | 15/12/2026 |
| Une ligne = | un pays et une année |
| Taille | 7 805 lignes × 19 colonnes (1,0 Mo) |
| Niveau | Intermédiaire |

Les émissions de CO₂ de chaque pays de 1990 à 2024, leur origine (charbon, pétrole, gaz), la population, le PIB et le mix électrique.

## Préparation déjà faite

- Les agrégats (« World », « Europe », « High-income countries »…) ont été retirés : il ne reste que des pays.
- Années 1990 à 2024 seulement ; 19 colonnes gardées sur plus de 200, renommées en français.
- Le mix électrique (fichier energy-data) a été joint par pays et par année.
- Région, sous-région et statut de « pays les moins avancés » ajoutés (classement des Nations unies, jeu `datasets/country-codes`).

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `pays` | Pays | nom en anglais |
| `code_iso` | Code du pays | code ISO à 3 lettres |
| `annee` | Année | 1990 à 2024 |
| `region` | Région du monde (Nations unies) | Afrique, Amériques, Asie, Europe, Océanie |
| `sous_region` | Sous-région (Nations unies) | Europe de l'Ouest, Afrique subsaharienne… |
| `pays_moins_avances` | Pays classé parmi les « pays les moins avancés » par les Nations unies | oui, non |
| `population` | Population | habitants |
| `pib` | Produit intérieur brut, corrigé de l'inflation et des différences de coût de la vie | dollars internationaux aux prix de 2011 |
| `co2_mt` | Émissions annuelles de CO₂ (hors changement d'usage des sols) | millions de tonnes (Mt) |
| `co2_par_habitant_t` | Émissions de CO₂ par habitant | tonnes par habitant |
| `co2_par_pib_kg` | Émissions de CO₂ par dollar de PIB | kg par dollar international |
| `co2_charbon_mt` | Émissions de CO₂ dues au charbon | Mt |
| `co2_petrole_mt` | Émissions de CO₂ dues au pétrole | Mt |
| `co2_gaz_mt` | Émissions de CO₂ dues au gaz | Mt |
| `part_co2_mondial` | Part des émissions mondiales de l'année | % |
| `energie_par_habitant_kwh` | Consommation d'énergie primaire par habitant | kWh par habitant |
| `part_renouvelables_elec` | Part de l'électricité produite par des renouvelables | % |
| `part_nucleaire_elec` | Part de l'électricité produite par le nucléaire | % |
| `part_fossiles_elec` | Part de l'électricité produite par le charbon, le pétrole et le gaz | % |

## Points d'attention

- Chaque pays apparaît une fois par année : les lignes ne sont pas indépendantes. Pour un test, travaillez sur une seule année (par exemple 2022) ; gardez les autres années pour l'évolution dans le temps.
- Le PIB s'arrête en 2022 et l'énergie en 2024 : les valeurs manquantes des dernières années ne sont pas des erreurs.
- L'Antarctique n'a pas de région dans le classement des Nations unies : sa région est vide.
- Les petits pays et territoires (îles, micro-États) pèsent autant que la Chine dans une moyenne de pays : dites si vous les gardez.
- Émissions et population sont très asymétriques : pensez au logarithme ou à la médiane.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- l'évolution des émissions par habitant en Europe depuis 1990
- le lien entre PIB par habitant et CO₂ par habitant
- la part des renouvelables dans l'électricité selon la région

## Citer ce jeu de données

Our World in Data. *CO₂ and Greenhouse Gas Emissions dataset* et *Energy dataset*. https://github.com/owid/co2-data ; https://github.com/owid/energy-data. Licence CC BY 4.0.
