v = float(input("Velocidade de rotacao: "))

c = float(input("Carga aplicada: "))

if v<1000:
    if c>5000:
        print("Rolamento de rolos cilíndricos")
    else:
        print("Rolamento de agulhas")
else:
    if c>5000:
        print("Rolamento cônico")
    else:
        print("Rolamento de esferas")