n = -1

opcao = {1: "introduzir novo socio", 2: "Listar socio", 3: "Procurar", 4: "Apagar socios", 5: "Sair"}

pro = {3.1: "Procurar por nome", 3.2: "Procurar por numero", 3.3: "Voltar"}

while n != 5:
    print(opcao)
    n = int(input("Qual o valor da opcao que quer? "))
    print("Escolheu:", opcao[n])
    if n == 3:
        p = -1
        
        while p!= 3.3:
            print(pro)
            p = float(input("Qual o valor da opcao que quer? "))
            print("Escolheu:", pro[p])
        
        
    

