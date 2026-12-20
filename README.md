# Plus riches, plus émetteurs ? Le CO₂ des pays du monde, 1990–2024

**Équipe :** Jae Heun Lee (seul) · Statistiques exploratoires, HETIC · décembre 2026

**Jeu de données :** `co2_energie`, émissions de CO₂ et énergie par pays ([fiche](catalogue/co2_energie/FICHE.md))

![Plus un pays est riche, plus il émet par habitant](figures/06_pib_co2.png)

*Lecture : chaque bulle est un pays en 2022 (taille = population). En échelle log-log, le nuage est presque une droite de pente 1,05 : un pays 10 fois plus riche émet en moyenne 11 fois plus de CO₂ par habitant. Les pays au-dessus de la droite (Trinité-et-Tobago, Kazakhstan, Mongolie) brûlent du pétrole, du gaz ou du charbon. Le Qatar, record de CO₂ par habitant, est presque sur la droite : sa richesse suffit à expliquer ses émissions. Ceux en dessous (Suisse, Suède, France, Paraguay) produisent leur électricité avec l'hydraulique ou le nucléaire.*

## Question

Qui émet le CO₂ dans le monde, et pourquoi ? Trois questions de départ, sur l'année 2022 :

1. **Richesse** : le CO₂ par habitant augmente-t-il proportionnellement au PIB par habitant ?
2. **Pays les moins avancés** : les pays les moins avancés (ONU) émettent-ils moins de CO₂ par habitant que les autres pays, et de combien ?
3. **Électricité** : la part d'électricité d'origine fossile dépend-elle de la région du monde, et une électricité plus renouvelable va-t-elle avec moins de CO₂ par habitant à richesse comparable ?

Une quatrième question suit l'évolution depuis 1990, l'année de référence du protocole de Kyoto.

## Jeu de données

Our World in Data (dépôts `co2-data` et `energy-data`, licence CC BY 4.0), à partir du Global Carbon Budget, du Maddison Project, de l'Energy Institute et d'Ember. Une ligne = un pays et une année : 7 805 lignes (223 pays × 35 années, 1990–2024). Les émissions sont des **estimations** calculées à partir des statistiques d'énergie, comptées sur le territoire où le combustible est brûlé.

Après la préparation, il reste **5 565 lignes : 159 pays d'au moins un million d'habitants × 35 années**. Les tests portent sur l'année 2022 (159 pays), dernière année où le PIB est connu.

## Le contexte en schémas

Le notebook commence par expliquer le phénomène physique et l'histoire, avec des schémas dessinés pour le projet ([`scripts/make_context_figures.py`](scripts/make_context_figures.py)).

| L'effet de serre | Du carbone au CO₂ |
|---|---|
| ![Effet de serre](figures/contexte/effet_de_serre.png) | ![Combustion](figures/contexte/combustion.png) |

![Frise historique : science du climat et diplomatie](figures/contexte/frise_historique.png)

![L'identité de Kaya](figures/contexte/kaya.png)

## Reproduire l'analyse

```bash
git clone https://github.com/jaeheunlee7/stats-exploratoires-lee.git
cd stats-exploratoires-lee
pip install -r requirements.txt
jupyter lab notebooks/analyse.ipynb
```

Puis, dans Jupyter : *Noyau → Redémarrer et tout exécuter*. Le notebook lit `catalogue/co2_energie/donnees.csv` et écrit ses figures dans `figures/`. Les schémas de contexte se régénèrent avec `python scripts/make_context_figures.py`.

## Résultats clés

1. **La richesse est le premier facteur des émissions par habitant.** Quand le PIB par habitant double, le CO₂ par habitant double aussi (×2,1 ; pente log-log de 1,05, IC à 95 % : 0,98 à 1,13). La corrélation est très forte : Spearman ρ = 0,90 sur 153 pays (p ≈ 10⁻⁵⁵). Le quart des pays le plus pauvre émet une médiane de 0,3 t de CO₂ par habitant, le quart le plus riche 7,3 t.
2. **Les pays les moins avancés émettent 13 fois moins par habitant que les autres.** Leur moyenne géométrique est de 0,28 t, contre 3,68 t (test de Welch sur le log, p ≈ 10⁻²⁵, d de Cohen = 2,8). Ils abritent 14 % de l'humanité mais n'émettent que 1,1 % du CO₂.
3. **Le mix électrique dépend de la région, et la richesse masque l'effet des renouvelables.** 78 % des pays d'Asie et d'Océanie ont une électricité majoritairement fossile, contre 37 % en Europe (khi-deux p = 0,0003, V de Cramér = 0,34). Plus d'électricité renouvelable va avec moins de CO₂ chez les pays à revenu moyen et élevé (ρ = −0,58 et −0,62). Chez les pays pauvres, le lien disparaît presque (ρ = −0,13) : ils émettent peu parce qu'ils consomment peu d'énergie.
4. **Depuis 1990, les émissions des 159 pays ont augmenté de 69 %** (de 22,2 à 37,4 milliards de tonnes). Par habitant, l'Europe baisse de 41 % et l'Asie-Océanie monte de 130 %. L'Afrique reste stable à 1 t. Sur les six années de baisse, quatre viennent d'une crise (ex-URSS, crise asiatique, crise financière, Covid) et deux du recul du charbon chinois (2015 et 2016). Aucune ne vient clairement d'une politique climatique.

![CO₂ par habitant, par région et pour six grands pays](figures/09_evolution_regions_pays.png)

*Lecture : l'Europe (11,1 → 6,5 t) et les Amériques (9,2 → 6,9 t) baissent, l'Asie et l'Océanie montent (2,1 → 4,9 t). La Chine (8,7 t en 2024) émet désormais plus par habitant que l'Allemagne, le Royaume-Uni et la France ; les États-Unis restent de loin les plus hauts.*

| Variable confondante : la richesse | Décomposition de Kaya, 1990 → 2022 |
|---|---|
| ![Renouvelables et CO₂ par tiers de richesse](figures/10_confusion_richesse.png) | ![Kaya](figures/12_kaya.png) |

## Ce que contient le notebook

[`notebooks/analyse.ipynb`](notebooks/analyse.ipynb), exécuté, en sept parties. Chaque tableau et chaque graphique est suivi d'une cellule « Ce que cela nous dit ».

| Partie | Méthodes | En plus des consignes |
|---|---|---|
| 0. Présentation | source, licence, mode de collecte, unité, population, dictionnaire, questions | schémas : effet de serre, combustion, frise historique, identité de Kaya |
| 1. Préparation | types, valeurs manquantes, doublons, valeurs aberrantes, champ de l'étude, bilan des lignes | carte des valeurs manquantes, le pic du Koweït en 1991 (puits incendiés) |
| 2. Quantitatives | position, dispersion, forme, histogrammes, boîtes, règle de Tukey, Q-Q plots | transformation log, « pays moyen » contre « humain moyen » |
| 3. Qualitatives | effectifs, fréquences, mode, modalités rares (Océanie regroupée) | fréquence des pays contre part de la population |
| 4. Croisements | région × CO₂ (η²), PIB × CO₂ (Pearson, Spearman, quartiles), région × mix (profils), évolution, variable confondante | concentration (Lorenz, Gini), découplage PIB / CO₂, décomposition de Kaya |
| 5. Tests | Student (Welch), khi-deux, corrélation de Spearman, avec H₀, conditions, p-valeur, taille de l'effet | test par permutation comparé à Welch, simulation de la variabilité d'une moyenne |
| 6. Conclusion | réponses chiffrées, cinq limites | pistes pour aller plus loin |

## Limites

- **Émissions territoriales, pas empreinte de consommation** : les biens fabriqués en Asie et consommés en Europe comptent pour l'Asie, ce qui flatte la baisse européenne.
- **Corrélation n'est pas causalité** : le lien richesse–CO₂ passe par l'énergie et se mêle à des variables absentes du fichier (climat, densité, ressources fossiles, structure de l'économie).
- **Biais de sélection** : les pays de moins d'un million d'habitants sont exclus, et 6 pays pauvres ou en guerre n'ont pas de PIB. L'unité est le pays : aucune conclusion ne vaut pour les individus.
- **Une seule année pour les tests** (2022, rebond d'après Covid et crise de l'énergie), sur un quasi-recensement des pays plutôt qu'un échantillon aléatoire.
- **Des données estimées** : CO₂ fossile seulement (ni méthane ni déforestation), part des renouvelables limitée à l'électricité, seuil de 50 % pour le mix électrique choisi par moi.

## Répartition du travail

Projet réalisé seul : Jae Heun Lee, pour toutes les parties du notebook, les schémas et le README.

## Usage de l'IA

J'ai utilisé **Claude (Anthropic)**, un assistant IA, tout au long du projet.

**Ce que l'IA a fait**
- **Le squelette et le code** : à partir du notebook modèle fourni par l'enseignant et des consignes du projet, l'IA a construit la structure de l'analyse et écrit le code du notebook et du script des schémas. Elle a aussi proposé les ajouts (décomposition de Kaya, découplage, test par permutation, simulation).
- **Les interprétations** : elle m'a aidé à les rédiger et à les approfondir, en me signalant des détails que j'aurais pu manquer.
- **Le contexte** : elle m'a aidé à chercher les photos et les éléments historiques et statistiques, comme les puits de pétrole en feu du Koweït en 1991.

**Ce que j'ai fait moi-même**
- **Les questions de départ**, écrites à la main, par curiosité, par culture générale et grâce à mes études préalables du sujet : j'ai travaillé dans le secteur de l'énergie.
- **La relecture et les corrections** : j'ai corrigé des erreurs d'écriture et des erreurs de compréhension de l'IA.
- **Le choix du contexte** : j'ai décidé quelles photos et quels faits historiques et statistiques ajouter, pour raconter une histoire autour des chiffres.
- **La compréhension des méthodes** : je me suis fait expliquer chaque notion (asymétrie, Shapiro-Wilk, η², Gini, chaque test) avec des exemples simples, et j'ai fait ajouter ces explications au notebook.
- **La vérification des chiffres** : j'ai exigé que chaque chiffre cité dans le texte soit calculé dans une cellule de code ou appuyé par une source.

## Sources

- **Données :** Our World in Data. *CO₂ and Greenhouse Gas Emissions dataset* et *Energy dataset*. https://github.com/owid/co2-data ; https://github.com/owid/energy-data. Licence CC BY 4.0.
- **Photos de la guerre du Golfe (partie 1.5) :** NASA, photo STS037-152-91, domaine public ; EdJF, « Kuwaiti Oil Well Fire », licence CC BY-SA 4.0 (Wikimedia Commons). Faits : GulfLINK (Département de la Défense des États-Unis), *Oil Well Fires*.
- **Bannière d'Electricity Maps (fin du notebook) :** dépôt open source [electricitymaps-contrib](https://github.com/electricitymaps/electricitymaps-contrib), licence AGPL-3.0. Electricity Maps est une marque d'Electricity Maps ApS ; ce projet n'y est pas affilié.
- **Faits utilisés dans les schémas :** facteurs d'émission par défaut du GIEC (*2006 IPCC Guidelines*, vol. 2, chap. 1) ; concentrations de CO₂ de la NOAA (Mauna Loa) ; incertitudes du *Global Carbon Budget*.
- **Code :** modèle du cours [thiagolefebure/stats-exploratoires-modele](https://github.com/thiagolefebure/stats-exploratoires-modele) ; aucun code copié d'un site ou d'un tutoriel ; assistant IA déclaré ci-dessus.

**Outils :** Python · pandas · NumPy · Matplotlib · seaborn · SciPy · statsmodels
