## 1. Besoin
### Region Choisie : Nouvelle-Aquitaine

#### De quels lycées parle-t-on ?
- Les 188 lycées de la région Nouvelle-Aquitaine, bac 2025 : 136 privés sous contrat, 52 publics
- Sur représentation du nombre de lycées privés sous contrat dans la région Nouvelle-Aquitaine
#### Mieux en quoi ?
- Taux de réussite au bac, taux de mentions ou valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)
 - L'exemple suit le taux de mentions
#### A élèves comparables ?
- IPS moyen : 126 dans les lycées privés sous contrat, 112 dans les lycées publics


## 2. Données
### Jeux de données : 
#### fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv

##### shape : (32485, 88) (32485 lignes, 88 colonnes)

liste des colonnes utiles : 

-   **'annee'** format YYYY
-   **'uai'**
-   **'secteur'**
-   **'libelle_region'**
-   **'taux_men_total'**
-   **'va_men_total'**

Données pour filtrer sur la région Nouvelle-Aquitaine


#### fr-en-ips-lycees-ap2023.csv
##### shape : (10905, 48) (10905 lignes, 48 colonnes)
liste des colonnes utiles : 
- **'rentree_scolaire'** format YYYY-YYYY
- **'academie'**
- **'uai'**
- **'ips_voie_gt'**