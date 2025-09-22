# no modifiques el nombre de ninguna variable, puedes crear nuevas
lista1 = [1, 12, 123]
lista2 = ["Bye", "Ciao", "Agur", "Adieu"]

# 1) Añadir a lista1: 1234 y "Hola"
lista1.append(1234)
lista1.append("Hola")

# 2) Añadir a lista2: "Adiós" y 1234
lista2.append("Adiós")
lista2.append(1234)

# 3) lista3: todos los elementos de lista1 excepto el último
lista3 = lista1[:-1]

# 4) lista4: todos los elementos de lista2 excepto el primero y el último
lista4 = lista2[1:-1]

# 5) lista5: elementos de lista4 más lista3
lista5 = lista4 + lista3

# (opcional) sanity check
#print(lista1, lista2, lista3, lista4, lista5, sep="\n")
