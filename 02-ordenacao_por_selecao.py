def busca_menor(array):
    menor_numero = array[0]
    menor_indice = 0
    for i in range(1, len(array)):
        if array[i] < menor_numero:
            menor_numero = array[i]
            menor_indice = i
    return menor_indice

def ordenacao_por_selecao(array):
    novo_array = []
    for i in range(len(array)):
        menor_numero = busca_menor(array)
        novo_array.append(array.pop(menor_numero))
    return novo_array

lista = [2, 1, 6, 3, 4, 7, -2, -1, 0, 8]
print(ordenacao_por_selecao(lista))
