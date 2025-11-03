print("== Menu de ensaios mecanicos ===")
print("1 - Inserir nova mediçao")
print("2 - Listar todas as mediçoes")
print("3 - Sair")

m = []

n = -1

while n!= 3:
    n = int(input("Que item pretende realizar? "))
    if n ==1:
        f = float(input("Qual a forca medida? "))
        d = float(input("Qual o deslocamento medida? "))
        v = {"f": f, "d": d}
        m.append(v)
        print(m)
        
    if n ==2:
       i = 1 
       for x in m:
            
            print("Medicao", i, " :", "F = ", x["f"], "N, d = ", x["d"], "mm")
            i=i+1