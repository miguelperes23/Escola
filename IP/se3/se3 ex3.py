import math

v = float(input("Velocidade:"))

o = float(input("Ângulo:"))

R = (v*v*math.sin(2*(math.degrees(o))))/9.8
H = (v*v*math.sin(math.degrees(o))*math.sin(math.degrees(o)))/9.8*2
print(R)
print(H)
