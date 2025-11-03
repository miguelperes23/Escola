ta = float(input("Tensao aplicada: "))

tc = float(input("Tensao de cedencia: "))

fs = tc/ta

if fs>=2:
    print("Projeto seguro")
elif 1<=fs<2:
    print("Projeto em zona de alerta")
elif fs<1:
    print("Projeto inseguro (risco de falha)")