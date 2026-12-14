## 1. Besoin
### Region Choisie : Nouvelle-Aquitaine

#### De quels lycées parle-t-on ?
- Les 188 lycées de la région Nouvelle-Aquitaine, bac 2025 : 52 privés sous contrat, 136 publics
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

## 3. Extraction
### Valeur NaN
-   Dans le jeu de données fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv, certaines valeurs sont manquantes (NaN) pour les colonnes va_men_total. comme j'analyserai principalement le taux de mentions, je ne supprimerai pas ces lignes.

| Colonne | Valeurs manquantes |
|---|---:|
| `uai` | 0 |
| `libelle_uai` | 0 |
| `libelle_region` | 0 |
| `secteur` | 0 |
| `annee` | 0 |
| `taux_men_total` | 0 |
| `va_men_total` | 7 |

- Dans le jeu de données fr-en-ips-lycees-ap2023.csv, aucune valeur n'est manquante pour les colonnes utiles.

| Variable | Valeurs manquantes |
|---|---:|
| `uai` | 0 |
| `nom_de_l_etablissement` | 0 |
| `region_academique` | 0 |
| `rentree_scolaire` | 0 |
| `secteur` | 0 |
| `ips_etab` | 0 |

## 4. Nettoyage

le netoyage a ete fait sur les collonnes principalement utilisées pour l'analyse : uai, secteur, libelle_region, taux_men_total, va_men_total, ips_voie_gt

Dans le module **besoin.py**

```python 
etab_na = etab_na[
        [
            "uai",
            "libelle_uai",
            "libelle_region",
            "secteur",
            "annee",
            "taux_men_total",
            "va_men_total",
            "presents_total",
        ]
    ]
```
```python
ips_na = ips_na[
        [
            "uai",
            "nom_de_l_etablissement",
            "region_academique",
            "rentree_scolaire",
            "secteur",
            "ips_etab",
        ]
    ]
```


## 5. Calcul

| Secteur | Nombre d'établissements | Taux de mentions moyen (%) | IPS moyen | VA mentions moyenne |
|---|---:|---:|---:|---:|
| Privé sous contrat | 52 | 71,5 | 126,0 | +0,7 |
| Public | 136 | 61,1 | 112,5 | -3,2 |

### Corrélation entre le taux de mentions et l'IPS : 0.57

## 6. Visualisation

### Les graph :

![mentions moyen](fig/secteur_taux_men.png "Taux de mentions moyen par secteur")

![corrélation](fig/corel_taux_men_ips.png "Corrélation entre le taux de mentions et l'IPS")

![tranches](fig/tranches-ips.png "Taux de mentions moyen par tranche d'IPS")


Au bac 2025, dans les 188 lycées de la région Nouvelle-Aquitaine, le taux de mentions moyen est de 71.5 % dans les lycées privés sous contrat et de 61.1 % dans les lycées publics ; à IPS comparable (110 à 140), l'écart entre les deux secteurs est de moins de 7 points ; la valeur ajoutée est légèrement positive pour le privé et negative pour le public (0.7 et -3.2 points).

