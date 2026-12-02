# soma sem descobrir o caso base e sem recursão
def soma(lista):
    total = 0
    for n in lista:
        total += n
    return total

# Escreva o código para a função soma, vista anteriormente
def soma2(lista):
    if lista == []:
        return 0
    return lista[0] + soma2(lista[1:])

lista = [7, 8, 32, 98, 11, 7, 51]
print(soma(lista))
print(soma2(lista))

# Escreva uma função recursiva que conte o número de itens em uma lista
def conta(lista):
    if lista == []:
        return 0
    return 1 + conta(lista[1:])

print(conta(lista))

# encontre o valor mais alto em uma lista
def maior(lista):
    if len(lista) == 2:
        return lista[0] if lista[0] > lista[1] else lista[1]
    sub_max = maior(lista[1:])
    return lista[0] if lista[0] > sub_max else sub_max

print(maior(lista))

# agora vamos fazer o quicksort, que é a forma mais rápida de ordenar uma lista. A gente escolhe um pivô e divide a lista entre menores e maiores que ele, e vai fazendo isso com cada lista que surge até sobrar apenas o valor base de cada uma
def quicksort(lista):
    if len(lista) < 2:
        return lista
    else:
        pivot = lista[0]
        minor = [i for i in lista[1:] if i <= pivot]
        major = [i for i in lista[1:] if i > pivot]
        return quicksort(minor) + [pivot] + quicksort(major)

print(quicksort(lista))

