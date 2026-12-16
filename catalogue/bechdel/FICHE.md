# Films et test de Bechdel

| | |
|---|---|
| Fichier | `catalogue/bechdel/donnees.csv` |
| Source | [FiveThirtyEight, dépôt GitHub data/bechdel](https://github.com/fivethirtyeight/data/tree/master/bechdel) |
| Producteur | FiveThirtyEight, à partir de BechdelTest.com et The-Numbers.com |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Extraction | 15/12/2026 |
| Une ligne = | un film sorti entre 1970 et 2013 |
| Taille | 1 794 lignes × 8 colonnes (0,1 Mo) |
| Niveau | Facile |

Un film réussit le test de Bechdel s'il contient au moins deux personnages féminins nommés, qui se parlent, d'autre chose que d'un homme. Le jeu croise ce test avec le budget et les recettes de 1 794 films.

## Préparation déjà faite

- 8 colonnes gardées sur 15, renommées en français ; résultats du test traduits.
- Montants : on a gardé les versions corrigées de l'inflation, en dollars de 2013.

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `titre` | Titre du film | texte |
| `annee` | Année de sortie | 1970 à 2013 |
| `imdb` | Identifiant IMDb | texte |
| `resultat_test` | Résultat détaillé du test, de la pire à la meilleure situation | moins de deux femmes, ne se parlent pas, parlent d'un homme, douteux, réussi |
| `test_reussi` | Le film réussit-il le test ? | oui, non |
| `budget_usd_2013` | Budget de production | dollars de 2013 |
| `recettes_usa_usd_2013` | Recettes en salles aux États-Unis | dollars de 2013 |
| `recettes_monde_usd_2013` | Recettes en salles dans le monde | dollars de 2013 |

## Points d'attention

- Budgets et recettes vont de quelques milliers à plusieurs milliards de dollars : la distribution est très asymétrique, le logarithme aide.
- Quelques recettes manquent : comptez-les avant de calculer.
- Les films viennent du site BechdelTest.com, rempli par des volontaires : ce n'est pas un tirage au hasard parmi tous les films. Dites ce que cela change pour vos conclusions.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- le budget des films qui réussissent ou ratent le test
- l'évolution de la réussite au test depuis 1970
- le rendement (recettes ÷ budget) selon le résultat du test

## Citer ce jeu de données

FiveThirtyEight. *The Dollar-And-Cents Case Against Hollywood's Exclusion of Women*, données `bechdel/movies.csv`. https://github.com/fivethirtyeight/data. Licence CC BY 4.0.
