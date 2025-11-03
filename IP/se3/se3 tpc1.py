import math
m = 12

o = float(input("Ângulo do plano: "))
u = float(input("Coeficiente de atrito: "))

P = m*9.8*math.sin(math.degrees(o))

N = m*9.8*math.cos(math.degrees(o))

F = P-u*N

print(P)
print(N)
print(F)