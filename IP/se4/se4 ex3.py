mv = ["Praga", "Madrid", "Istambul", "Berlin", "Amsteram"]

print(mv)

n = input("Nova cidade: ")
i = int(input("Índice da posição da nova cidade na lista: "))
        
mv.insert(i, n)

print(mv)