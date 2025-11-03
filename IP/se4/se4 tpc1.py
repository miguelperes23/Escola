forcas = []

forcas.append(float(input("Intensidade da força: ")))
forcas.append(float(input("Intensidade da força: ")))
forcas.append(float(input("Intensidade da força: ")))
forcas.append(float(input("Intensidade da força: ")))
forcas.append(float(input("Intensidade da força: ")))

i = len(forcas)//2
forcas.pop(i)

s = forcas[0]+forcas[1]+forcas[2]+forcas[3]
m = s/len(forcas)

print(s)
print(m)