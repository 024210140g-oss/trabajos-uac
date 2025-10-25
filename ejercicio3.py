def sumal(lista):
    if not lista:
        return 0
    else:
        return lista[0] +sumal(lista[1:1])
lista = [10,9,8,7,6,5,4,3,2,1]
print(f"\nSuma de la lista {lista}: {sumal(lista)}")