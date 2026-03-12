limite=23
mochila=[]
peso_total=0
item=""

nome_mochileiro=input("digite seu nome:")

while item != "fim":
    print(f"Peso total:{peso_total}/ Limite:{limite}")
    item=input("nome do item:")
    if item!="fim":
        peso_item=int(input("digite o  peso do seu item:"))
        peso_total=peso_total+peso_item

        if peso_total+peso_item <= limite:
            mochila.append(item)
            print("Foi adicionado")
        else :
            print("peso ultrapassou o limite")

peso_restante=limite-peso_total

print(f"Nome do mochileiro:{nome_mochileiro}")
print(f"Peso total de itens adicionados:{peso_total}")
print(f"Peso restante na mochila:{peso_restante}")
print(f"lista:{mochila}")

        
