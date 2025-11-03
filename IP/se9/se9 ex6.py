p = input("Deseja gravar os dados num ficheiro? sim ou nao: ")

while p != "sim" and p != "nao":
    p = input("Responde sim ou nao: ")
if p == "sim":
    nome_ficheiro = input("Nome do ficheiro que comece com a palavra cidades: ")
    