mc = {"usd":0.97, "yen":142.94, "libra":0.86, "franco suico":0.97, "real":5.12}

print(list(c.keys()))

m = input("Qual moeda quer saber o cambio? ")

m = m.lower()

print(c[m])