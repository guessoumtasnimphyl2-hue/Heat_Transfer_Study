
# Etude du transfert thermique dans une paroi plane

# Donnees physiques
T_chaud = 30.0
T_froid = 10.0
h1 = 10.0
h2 = 20.0
e = 0.20
lambda_ = 1.5

# Resistances thermiques
R1 = 1 / h1
Rmur = e / lambda_
R2 = 1 / h2

# Calcul du flux thermique
Rtot = R1 + Rmur + R2
q = (T_chaud - T_froid) / Rtot

# Temperatures des surfaces
Ts1 = T_chaud - q * R1
Ts2 = T_froid + q * R2

# Affichage des resultats
print("Resistance totale =", Rtot, "m2.K/W")
print("Flux thermique =", q, "W/m2")
print("Temperature surface chaude =", Ts1, "°C")
print("Temperature surface froide =", Ts2, "°C")
