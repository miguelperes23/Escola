n = -1

opcao = {1: "introduzir novo socio", 2: "Listar socio", 3: "Procurar", 4: "Apagar socios", 5: "Sair"}

#n = int(input("Qual o valor da opcao que quer? "))

while n != 5:
    
    print(opcao)
    n = int(input("Qual o valor da opcao que quer? "))
    print("Escolheu:", opcao[n]) 



