from besoin import analyse_besoin
from calcul import analyse_secteur, analyse_tranche
from filtre import traitement

taux_na, ips_na = analyse_besoin()

etab = traitement(taux_na, ips_na)
analyse_secteur(etab)
analyse_tranche(etab)
