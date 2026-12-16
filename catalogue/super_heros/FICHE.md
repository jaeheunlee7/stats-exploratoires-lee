# Personnages de bandes dessinées Marvel et DC

| | |
|---|---|
| Fichier | `catalogue/super_heros/donnees.csv` |
| Source | [FiveThirtyEight, dépôt GitHub data/comic-characters](https://github.com/fivethirtyeight/data/tree/master/comic-characters) |
| Producteur | FiveThirtyEight, à partir des wikis de fans Marvel Wikia et DC Wikia (collecte de 2014) |
| Licence | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Extraction | 15/12/2026 |
| Une ligne = | un personnage |
| Taille | 23 272 lignes × 10 colonnes (1,8 Mo) |
| Niveau | Facile |

Plus de 23 000 personnages des univers Marvel et DC, avec leur camp, leur sexe, leur type d'identité et le nombre de numéros dans lesquels ils apparaissent.

## Préparation déjà faite

- Les fichiers Marvel et DC ont été réunis ; la colonne `univers` dit d'où vient chaque ligne.
- 10 colonnes gardées, renommées en français ; identité, camp, sexe et statut traduits.
- Couleurs des yeux et des cheveux laissées en anglais, sans le mot « Eyes » ou « Hair ».

Rien d'autre n'a été modifié : les valeurs manquantes, les valeurs extrêmes et les textes hétérogènes sont ceux de la source. Les nettoyer fait partie de votre travail.

## Dictionnaire des variables

À vous de déterminer le type de chaque variable (quantitative continue ou discrète, qualitative nominale ou ordinale, date).

| Colonne | Description | Unité ou modalités |
|---|---|---|
| `univers` | Univers d'origine | Marvel, DC |
| `nom` | Nom du personnage | texte |
| `identite` | Type d'identité | secrète, publique, pas de double identité, connue des autorités, inconnue |
| `camp` | Camp du personnage | gentil, méchant, neutre, ancien criminel |
| `sexe` | Sexe du personnage | masculin, féminin, agenre, sans genre, genre fluide, transgenre |
| `vivant` | Le personnage est-il vivant (en 2014) ? | oui, non |
| `yeux` | Couleur des yeux | en anglais : Blue, Brown, Black… |
| `cheveux` | Couleur des cheveux | en anglais : Black, Brown, Blond… |
| `apparitions` | Nombre de numéros où le personnage apparaît (en 2014) | nombre |
| `annee_premiere_apparition` | Année de la première apparition | année |

## Points d'attention

- Le nombre d'apparitions est extrêmement asymétrique : la plupart des personnages apparaissent quelques fois, quelques héros des milliers de fois. Médiane et logarithme sont vos amis.
- Beaucoup de modalités rares (couleurs de cheveux, sexes peu représentés) : regroupez-les ou retirez-les, en le justifiant.
- Les wikis sont écrits par des fans : les personnages populaires sont mieux renseignés que les autres.

## Pour démarrer

Quelques directions possibles, à transformer en questions précises :

- la place des personnages féminins selon l'époque de création
- les apparitions des gentils et des méchants
- Marvel et DC : les mêmes choix ?

## Citer ce jeu de données

FiveThirtyEight. *Comic Books Are Still Made By Men, For Men And About Men*, données `comic-characters`. https://github.com/fivethirtyeight/data. Licence CC BY 4.0.
