v = []

v.append(float(input("Velocidade: ")))
v.append(float(input("Velocidade: ")))
v.append(float(input("Velocidade: ")))

v2 = v.copy()

v.sort()

print(v)
print(v2)
print(v[len(v)-1]-v[0])