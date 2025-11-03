u = input("Que unidade deseja converter para C? K ou F? ")

v = float(input("Qual a temperatura? "))

if u=="K":
    print(v,"K = ", v-273.15,"C")
else:
    print(v,"F = ", (5/9)*(v-32),"C")
    