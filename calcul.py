import matplotlib.pyplot as plt
import pandas as pd


def analyse_secteur(df):
    """
    Analyse du secteur des établissements
    """

    # Par secteur : nombre de lycées, taux de mentions moyen, IPS moyen, valeur ajoutée moyenne

    print("\nAnalyse par secteur :", end="\n\n")
    print(
        f"Le nombre d'établissements privés sous contrat est de {df[df['secteur'] == 'privé sous contrat']['uai'].nunique()}, "
        f"contre {df[df['secteur'] == 'public']['uai'].nunique()} pour les établissements publics."
    )

    df_secteur = (
        df.groupby("secteur")
        .agg(
            nb_etab=("uai", "nunique"),
            taux_men_moyen=("taux_men_total", "mean"),
            ips_moyen=("ips_etab", "mean"),
            va_men_moyenne=("va_men_total", "mean"),
        )
        .round(1)
    )
    print("\nTableau récapitulatif par secteur :")
    print(df_secteur)

    ecart = (
        df_secteur.loc["privé sous contrat", "taux_men_moyen"]
        - df_secteur.loc["public", "taux_men_moyen"]
    )

    # plot taux de mentions moyen par secteur
    fig_taux_men_moyen, ax_taux_men_moyen = plt.subplots()
    ax_taux_men_moyen.bar(
        df_secteur.index,
        df_secteur["taux_men_moyen"],
    )
    ax_taux_men_moyen.set_title("Taux de mentions moyen par secteur")
    ax_taux_men_moyen.annotate(
        f"Écart : {ecart:.1f} points",
        xy=(1, 65),
        ha="center",
        color="red",
    )
    fig_taux_men_moyen.savefig("fig/secteur_taux_men.png")

    # plot taux de mentions moyen par secteur
    fig_corel, ax_corel = plt.subplots()

    # colors_secteur = df["secteur"].map(
    #     {"privé sous contrat": "blue", "public": "orange"}
    # )
    ax_corel.scatter(
        df[df["secteur"] == "public"]["ips_etab"],
        df[df["secteur"] == "public"]["taux_men_total"],
        s=df[df["secteur"] == "public"]["presents_total"] / 8,
        c="orange",
        label="Public",
    )
    ax_corel.scatter(
        df[df["secteur"] == "privé sous contrat"]["ips_etab"],
        df[df["secteur"] == "privé sous contrat"]["taux_men_total"],
        s=df[df["secteur"] == "privé sous contrat"]["presents_total"] / 8,
        c="blue",
        label="Privé sous contrat",
    )
    ax_corel.scatter(
        df[df["uai"] == "0640011P"]["ips_etab"],
        df[df["uai"] == "0640011P"]["taux_men_total"],
        s=100,
        c="green",
        marker="*",
        label="Lycée Louis de Foix",
    )
    ax_corel.legend()

    ax_corel.set_title("Corrélation entre le taux de mentions et l'IPS")

    fig_corel.savefig("fig/corel_taux_men_ips.png")

    # calcul de la corrélation entre le taux de mentions et l'IPS
    corr = df["taux_men_total"].corr(df["ips_etab"])
    print(f"\nCorrélation entre le taux de mentions et l'IPS : {corr:.2f}")


def analyse_tranche(df):
    """
    Analyse par tranche d'IPS
    """

    # Une couleur par secteur, la même dans les deux graphes
    couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

    # 2. Taux de mentions moyen par tranche d'IPS et par secteur
    bornes = [0, 110, 125, 140, 200]
    noms = ["moins de 110", "110 à 125", "125 à 140", "plus de 140"]
    df["tranche"] = pd.cut(df["ips_etab"], bins=bornes, labels=noms)

    moyennes = df.groupby(["tranche", "secteur"], observed=False)[
        "taux_men_total"
    ].mean()
    tableau = moyennes.unstack()
    print(tableau.round(1))
    print(df.groupby(["tranche", "secteur"], observed=False).size().unstack())

    tableau.plot(kind="bar")
    plt.xlabel("Tranche d'IPS")
    plt.ylabel("Taux de mentions moyen, en %")
    plt.title("Taux de mentions moyen par tranche d'IPS")
    plt.xticks(rotation=0)
    plt.savefig("fig/tranches-ips.png")
    # plt.show()


def calcul_tr_tranche_moyen(df):
    """
    Calcul du taux de réussite pour la tranche de de 110 à 140
    """
    df_tranche = df[(df["ips_etab"] >= 110) & (df["ips_etab"] <= 140)]
    tr_tranche_privee = df_tranche[df_tranche["secteur"] == "privé sous contrat"][
        "taux_men_total"
    ].mean()
    tr_tranche_public = df_tranche[df_tranche["secteur"] == "public"][
        "taux_men_total"
    ].mean()
    print(
        f"\nTaux de mentions moyen dans le secteur 'privé sous contrat' pour la tranche d'IPS 110 à 140 : {tr_tranche_privee:.1f} %"
    )
    print(
        f"\nTaux de mentions moyen dans le secteur 'public' pour la tranche d'IPS 110 à 140 : {tr_tranche_public:.1f} %"
    )

    print(
        f"\nÉcart entre les deux secteurs pour la tranche d'IPS 110 à 140 : {tr_tranche_privee - tr_tranche_public:.1f} points"
    )
