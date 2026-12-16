<!--
MODE D'EMPLOI DU MODÈLE : supprimez ce bloc quand votre README est rempli.

1. Sur la page GitHub du modèle, cliquez sur « Use this template » puis « Create a new repository ».
   Nom : stats-exploratoires-nom1-nom2 (vos deux noms de famille ; un seul si vous êtes seul).
   Visibilité : Public. Une seule personne de l'équipe crée le dépôt.
2. En équipe : Settings > Collaborators > Add people, et invitez votre binôme. Chacun fait des commits.
3. Envoyez le lien du dépôt par le formulaire du cours, avec vos noms, votre jeu et vos questions.
4. Récupérez le dépôt sur votre ordinateur (git clone, GitHub Desktop, ou « Code > Download ZIP »),
   installez les bibliothèques (pip install -r requirements.txt) et ouvrez notebooks/analyse.ipynb.
   Sur Google Colab : ouvrez le notebook depuis GitHub, puis exécutez dans une première cellule
   !git clone <lien de votre dépôt> et %cd <nom du dépôt>/notebooks ; supprimez cette cellule à la fin.
5. Un commit à la fin de chaque partie. Remplissez ce README à la fin du jour 2.
   Les figures à montrer ici s'enregistrent dans figures/ avec sauver_figure(fig, "nom") dans le notebook.
-->

# Titre de votre projet

**Équipe :** Prénom Nom, Prénom Nom · Statistiques exploratoires · *date*

**Jeu de données :** *nom du jeu* ([fiche](catalogue/nom_du_jeu/FICHE.md))

## Question

*En deux ou trois phrases : ce que vous avez voulu savoir, et vos questions de départ.*

## Jeu de données

*Une ou deux phrases : source, licence, ce que représente une ligne, combien de lignes vous avez gardées après la préparation.*

## Reproduire l'analyse

```bash
git clone https://github.com/<pseudo>/stats-exploratoires-nom1-nom2.git
cd stats-exploratoires-nom1-nom2
pip install -r requirements.txt
jupyter lab notebooks/analyse.ipynb
```

Puis, dans Jupyter : *Noyau → Redémarrer et tout exécuter*.

## Résultats clés

*3 résultats, chacun avec son chiffre. Une figure, suivie d'une phrase de lecture.*

1. 
2. 
3. 

![Titre de la figure](figures/nom_de_la_figure.png)

*Lecture de la figure.*

## Limites

- 
- 

## Répartition du travail

*En équipe : qui a fait quoi (parties du notebook, README, relecture). Chacun doit pouvoir expliquer tout le notebook.*

## Usage de l'IA

*Outils utilisés (ChatGPT, Claude, Copilot…), ce que vous leur avez demandé, pour quelle partie, et ce que vous avez gardé ou modifié. Si vous n'en avez pas utilisé, écrivez-le.*

## Sources

- Données : *la citation donnée en bas de la fiche du jeu*
- Code repris d'un site ou d'un tutoriel : *lien, et partie du notebook concernée*
