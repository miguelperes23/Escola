r = input("o ruido aumenta com a velocidade? ")

if r == "sim":
    m = input("o ruido e metalico? ")
    
    if m == "sim":
        print("significa desgaste do rolamento")
    else:
        print("significa desiquilibrio do eixo")
else:
    i = input("o ruido e intermitente? ")
    
    if i == "sim":
        print("significa folga mecanica")
    else:
        print("significa desalinhamento")    