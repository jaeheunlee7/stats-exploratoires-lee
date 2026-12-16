# Aéroports du monde

| | |
|---|---|
| Fichier | `catalogue/aeroports/donnees.csv` |
| Source | [OurAirports, dépôt GitHub ourairports-data](https://github.com/davidmegginson/ourairports-data) |
| Producteur | OurAirports, base collaborative tenue par David Megginson et ses contributeurs |
| Licence | Domaine public : réutilisation libre, citer la source reste une bonne pratique |
| Extraction | 15/12/2026 |
| Une ligne = | un aéroport, un héliport ou une hydrobase en activité |
| Taille | 72 750 lignes × 14 colonnes (8,1 Mo) |
| Niveau | Intermédiaire |

Tous les terrains d'aviation recensés par OurAirports, des grands aéroports internationaux aux héliports d'hôpitaux, avec leur altitude et les caractéristiques de leur plus longue piste.

## Préparation déjà faite

- Les terrains fermés ont été retirés.
- Pistes : les pistes fermées ont été retirées ; on a gardé le nombre de pistes de chaque terrain et les caractéristiques de la plus longue (longueur, largeur, revêtement, éclairage).
- Types, continents et réponses oui/non traduits ; codes pays remplacés par le nom du pays (en anglais).

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `code` | Identifiant du terrain (souvent le code OACI) | texte |
| `nom` | Nom du terrain | texte |
| `type` | Type de terrain | petit aéroport, aéroport moyen, grand aéroport, héliport, hydrobase, aire de ballons |
| `continent` | Continent | Afrique, Amérique du Nord, Amérique du Sud, Antarctique, Asie, Europe, Océanie |
| `pays` | Pays | nom en anglais |
| `altitude_ft` | Altitude du terrain | pieds (1 pied = 0,3048 m) |
| `service_regulier` | Le terrain accueille-t-il des vols commerciaux réguliers ? | oui, non |
| `latitude` | Latitude | degrés |
| `longitude` | Longitude | degrés |
| `nb_pistes` | Nombre de pistes en service (0 si aucune n'est recensée) | nombre |
| `longueur_piste_max_ft` | Longueur de la plus longue piste | pieds |
| `largeur_piste_max_ft` | Largeur de cette piste | pieds |
| `revetement_piste` | Revêtement de cette piste, tel que saisi par les contributeurs | codes et mots en anglais : ASP, ASPH, CON, TURF, Grass, GRVL… |
| `piste_eclairee` | Cette piste est-elle éclairée ? | oui, non |

## Points d'attention

- Le revêtement est saisi librement : `ASP`, `ASPH` et `Asphalt` désignent la même chose. Regroupez les codes en quelques familles (dur, herbe, gravier, eau…) avant de les compter.
- Les unités sont américaines (pieds) : convertissez en mètres pour vos résultats.
- Un héliport n'a souvent pas de piste recensée : pensez-y avant de comparer les longueurs de piste.
- Plus de la moitié des terrains sont en Amérique du Nord : les comparaisons entre continents portent sur des groupes de tailles très différentes.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- l'altitude des terrains selon le continent
- la longueur des pistes des terrains avec et sans vols réguliers
- le revêtement des pistes selon le continent

## Citer ce jeu de données

OurAirports. *ourairports-data*, extraction du 15/12/2026. https://github.com/davidmegginson/ourairports-data. Domaine public.
