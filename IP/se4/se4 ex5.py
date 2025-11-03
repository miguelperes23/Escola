v = float(input("Qual a tensao: "))

a = float(input("Qual a corrente: "))

d = {"tensao": v, "corrente": a}

v = v+2*v

d.update({"tensao": v+2*v})

p = v*a

d = {"tensao": v, "corrente": a, "potencia": p}

print(d)