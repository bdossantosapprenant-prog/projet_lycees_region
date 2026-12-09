from besoin import analyse_besoin
from filtre import traitement

taux_na, ips_na = analyse_besoin()

etab = traitement(taux_na, ips_na)
