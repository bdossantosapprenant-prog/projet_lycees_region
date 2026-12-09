import pandas as pd


def analyse_besoin():
    print("Analyse du besoin :", end="\n\n")
    etab_fr = pd.read_csv(
        "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
    )
    ips = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")
    etab_na = etab_fr[
        (etab_fr["libelle_region"] == "NOUVELLE-AQUITAINE") & (etab_fr["annee"] == 2025)
    ]
    print(
        f"j'ai {etab_na['uai'].nunique()} établissements différents dans la région NOUVELLE-AQUITAINE pour l'année 2025, et {etab_na.shape[0]} lignes au total dans ma Dataframe"
    )
    print(
        f"Le taux de mentions moyen pour la région NOUVELLE-AQUITAINE tous secteurs confondus est de {etab_na['taux_men_total'].mean().round():.0f} %"
    )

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
    print("Mon ancien lycée :")
    print(etab_na[etab_na["libelle_uai"].str.contains("FOIX")])

    ips_na = ips[
        (ips["rentree_scolaire"] == "2024-2025")
        & (ips["region_academique"] == "NOUVELLE-AQUITAINE")
        & (ips["uai"].isin(etab_na["uai"].unique()))
    ]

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
    print(
        "L'IPS moyen des établissements privés sous contrat est de "
        f"{ips_na[ips_na['secteur'] == 'privé sous contrat']['ips_etab'].mean().round():.0f}, "
        "contre "
        f"{ips_na[ips_na['secteur'] == 'public']['ips_etab'].mean().round():.0f} "
        "pour les établissements publics."
    )
    return etab_na, ips_na
