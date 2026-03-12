lista=[20,34,56,78]

print(lista)
print('Elementos:',len(lista))
print(lista[1])
print(lista[-3])

# lista[-2]=50
print(lista)


lista.insert(-2,50)
print(lista)


lista.append(90)
print(lista)

lista2=['a','b','c']
lista.extend(lista2)
print(lista)


lista.remove('a')
print(lista)


lista.remove('b')
print(lista)


lista.pop(-1) 
print(lista)


lista.sort()
print(lista)

del lista[-1]
print(lista)

# del lista

# lista.clear()
# print(lista)


for item in lista:
    print(item)


lista=[['a','b'],
      ['10','20']]
print(lista[0][1])