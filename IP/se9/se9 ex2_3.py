cidades = [{'nome':'Braga', 'lat':41, 'lon':8},
{'nome':'Abrantes', 'lat':39.46, 'lon':8.20},
{'nome':'Elvas', 'lat':38.87, 'lon':7.17},
{'nome':'Lisboa','lat':38.73,'lon':9.15},
{'nome':'Viseu', 'lat':40.66, 'lon':7.91},
{'nome':'Moura', 'lat':38.12,'lon':7.50}]

#x=0
#portugal={"lat":39.694, "lon":8.130}
#for n in cidades:
#    if n['lat']-portugal['lat']>0:
#        x=x+1
#        print("Cidade ", n['nome'], "Posicao ", cidades.index(n))
#print(x)
encontrada=False
for n in cidades:
    if n['nome']=="Porto":
        encontrada=True
if encontrada==True:
    print("A cidade do Porto está na lista")
else:
    print("A cidade do Porto não está na lista")



if "Porto" in [n['nome'] for n in cidades]:
    print("A cidade do Porto está na lista")
else:
    print("A cidade do Porto não está na lista")
