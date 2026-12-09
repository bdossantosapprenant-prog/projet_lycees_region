def traitement(dfa, dfb):
    """
    Nettoyage des données pour ne garder que les colonnes utiles
    """
    result = dfa.merge(dfb[["uai", "ips_etab"]], on="uai")
    return result
