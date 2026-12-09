import matplotlib.pyplot as plt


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
