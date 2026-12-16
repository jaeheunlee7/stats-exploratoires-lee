# Films biographiques (biopics), 1915–2014

| | |
|---|---|
| Fichier | `catalogue/biopics/donnees.csv` |
| Source | [FiveThirtyEight, dépôt GitHub data/biopics](https://github.com/fivethirtyeight/data/tree/master/biopics) |
| Producteur | FiveThirtyEight, à partir d'IMDb |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Extraction | 15/12/2026 |
| Une ligne = | un sujet d'un film biographique (un film qui raconte plusieurs vies occupe plusieurs lignes) |
| Taille | 761 lignes × 10 colonnes (0,1 Mo) |
| Niveau | Intermédiaire |

761 lignes sur les films biographiques sortis entre 1915 et 2014 : qui on raconte (métier, sexe), qui joue le rôle, d'où vient le film et ce qu'il a rapporté.

## Préparation déjà faite

- 10 colonnes gardées sur 14, renommées en français ; types de sujet et sexe traduits.
- Les recettes sont laissées telles quelles, en texte.

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `titre` | Titre du film | texte |
| `pays_production` | Pays de production | US, UK, Canada et combinaisons |
| `annee_sortie` | Année de sortie | année |
| `recettes_usa` | Recettes en salles aux États-Unis, en texte | « $56.7M », « $850K », « - » si inconnu |
| `realisateur` | Réalisateur ou réalisatrice | texte |
| `nb_sujets` | Nombre de personnes réelles racontées dans le film | nombre |
| `sujet` | Personne racontée | texte |
| `type_sujet` | Ce qui a rendu cette personne connue | Sportif, Musicien, Criminel, Militaire… |
| `sexe_sujet` | Sexe de la personne racontée | homme, femme |
| `interprete` | Acteur ou actrice qui joue cette personne | texte |

## Points d'attention

- `recettes_usa` est du texte : il faut retirer le « $ », convertir « M » (millions) et « K » (milliers), et traiter « - » comme une valeur manquante. Comptez ce qui reste.
- Un film à plusieurs sujets occupe plusieurs lignes : pour une question sur les films (recettes, pays), dédoublonnez par titre ; pour une question sur les personnes racontées, gardez toutes les lignes.
- Beaucoup de types de sujet ne comptent que quelques lignes : regroupez-les.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- les recettes des biopics selon le type de personne racontée
- la place des femmes parmi les sujets, et son évolution
- les biopics britanniques et américains

## Citer ce jeu de données

FiveThirtyEight. *'Straight Outta Compton' Is The Rare Biopic Not About White Dudes*, données `biopics/biopics.csv`. https://github.com/fivethirtyeight/data. Licence CC BY 4.0.
