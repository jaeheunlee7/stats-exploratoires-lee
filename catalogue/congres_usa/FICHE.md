# Âge des membres du Congrès américain, 1919–2023

| | |
|---|---|
| Fichier | `catalogue/congres_usa/donnees.csv` |
| Source | [FiveThirtyEight, dépôt GitHub data/congress-demographics](https://github.com/fivethirtyeight/data/tree/master/congress-demographics) |
| Producteur | FiveThirtyEight, à partir du Biographical Directory of the United States Congress et de VoteView |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Extraction | 15/12/2026 |
| Une ligne = | un membre du Congrès pendant une législature |
| Taille | 29 120 lignes × 12 colonnes (3,3 Mo) |
| Niveau | Facile |

Chaque sénateur et chaque représentant des États-Unis, pour chaque législature de deux ans de 1919 à 2023 : son âge au début de la législature, son parti, sa chambre et son ancienneté.

## Préparation déjà faite

- 12 colonnes gardées sur 13, renommées en français ; chambres et partis traduits.
- Partis : 100 = Démocrate, 200 = Républicain, tous les autres codes regroupés dans « Autre ».

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `legislature` | Numéro de la législature (le 118e Congrès siège de 2023 à 2025) | 66 à 118 |
| `debut_legislature` | Premier jour de la législature | date AAAA-MM-JJ |
| `chambre` | Chambre où siège l'élu | Chambre des représentants, Sénat |
| `etat` | État représenté | code postal à 2 lettres |
| `parti` | Parti | Démocrate, Républicain, Autre |
| `nom` | Nom de l'élu | texte |
| `identifiant` | Identifiant unique de l'élu | texte |
| `date_naissance` | Date de naissance | date AAAA-MM-JJ |
| `nb_legislatures` | Nombre de législatures déjà effectuées, celle-ci comprise, toutes chambres confondues | nombre |
| `nb_legislatures_chambre` | Nombre de législatures effectuées dans cette chambre | nombre |
| `age` | Âge au premier jour de la législature | années |
| `generation` | Génération selon l'année de naissance, de la plus ancienne à la plus récente | Gilded, Progressive, Missionary, Lost, Greatest, Silent, Boomers, Gen X, Millennial, Gen Z |

## Points d'attention

- Un élu apparaît une fois par législature : un sénateur de longue date occupe des dizaines de lignes. Pour un test, travaillez sur une seule législature, ou dites pourquoi vous ne le faites pas.
- Les générations les plus anciennes et les plus récentes comptent très peu de lignes (Gen Z : 1).
- Ancienneté et âge sont liés par construction : un élu ancien est forcément plus âgé.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- le Congrès vieillit-il ?
- l'âge des sénateurs et des représentants
- l'ancienneté selon le parti

## Citer ce jeu de données

FiveThirtyEight. *Congress Today Is Older Than It's Ever Been*, données `congress-demographics/data_aging_congress.csv`. https://github.com/fivethirtyeight/data. Licence CC BY 4.0.
