import pandas as pd

taux_me = pd.read_csv(
    "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv", sep=";"
)
df = pd.read_csv("data/fr-en-ips-lycees-ap2023.csv", sep=";")


print(taux_me.columns)
print(taux_me[["annee", "uai", "libelle_region"]].head())
print(taux_me["libelle_region"].unique())
# print(taux_me.shape)
# print(taux_me.head())
# print(df.columns)
# print(df.shape)
# print(df[["uai", "academie", "ips_voie_gt"]].head())
