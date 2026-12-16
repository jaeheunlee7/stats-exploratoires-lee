# Météo quotidienne de dix villes américaines, juillet 2014 – juin 2015

| | |
|---|---|
| Fichier | `catalogue/meteo_usa/donnees.csv` |
| Source | [FiveThirtyEight, dépôt GitHub data/us-weather-history](https://github.com/fivethirtyeight/data/tree/master/us-weather-history) |
| Producteur | FiveThirtyEight, à partir des relevés publiés par Weather Underground |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Extraction | 15/12/2026 |
| Une ligne = | une ville et un jour |
| Taille | 3 650 lignes × 15 colonnes (0,3 Mo) |
| Niveau | Facile |

Pour dix grandes villes des États-Unis et chaque jour d'une année, la température et les précipitations mesurées, comparées aux normales et aux records depuis 1880.

## Préparation déjà faite

- Les dix fichiers (un par station) ont été réunis ; les colonnes `ville` et `station` disent d'où vient chaque ligne.
- Colonnes renommées en français. Unités d'origine conservées (degrés Fahrenheit, pouces).

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `ville` | Ville | 10 villes |
| `station` | Code de la station météo | texte |
| `date` | Jour de la mesure | texte au format AAAA-M-J |
| `temp_moy_f` | Température moyenne du jour | °F |
| `temp_min_f` | Température minimale du jour | °F |
| `temp_max_f` | Température maximale du jour | °F |
| `temp_min_normale_f` | Minimale moyenne de ce jour de l'année depuis 1880 (la « normale ») | °F |
| `temp_max_normale_f` | Maximale moyenne de ce jour de l'année depuis 1880 | °F |
| `record_min_f` | Record de froid pour ce jour de l'année depuis 1880 | °F |
| `record_max_f` | Record de chaleur pour ce jour de l'année depuis 1880 | °F |
| `annee_record_min` | Année du record de froid | année |
| `annee_record_max` | Année du record de chaleur | année |
| `precipitations_in` | Pluie ou neige tombée ce jour-là | pouces (1 pouce = 25,4 mm) |
| `precipitations_normales_in` | Précipitations moyennes de ce jour de l'année depuis 1880 | pouces |
| `record_precipitations_in` | Record de précipitations pour ce jour de l'année | pouces |

## Points d'attention

- Unités américaines : °C = (°F − 32) ÷ 1,8 et 1 pouce = 25,4 mm. Convertissez avant d'interpréter.
- La date est du texte : convertissez-la avec `pd.to_datetime` pour créer le mois ou la saison, vos variables qualitatives.
- La plupart des jours, il ne pleut pas : la distribution des précipitations a un énorme pic à zéro.
- Les jours d'une même ville se suivent et se ressemblent : un test entre villes compare des séries, pas des tirages indépendants. Dites-le dans vos limites.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- les villes au climat le plus variable
- l'écart entre la température mesurée et la normale selon la saison
- les jours de pluie selon la ville et le mois

## Citer ce jeu de données

FiveThirtyEight. *What 12 Months Of Record-Setting Temperatures Looks Like Across The U.S.*, données `us-weather-history`. https://github.com/fivethirtyeight/data. Licence CC BY 4.0.
