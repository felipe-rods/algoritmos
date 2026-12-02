# importar deque para se comportar como uma fila FOFO (first in, first out), e poder tirar o primeiro item da lista com .popleft()
from collections import deque 

# o grafo, que é as minhas conexões diretas, e as conexões das minhas conexões. Cada nome à esquerda aponta para os nomes à direita
grafo = {
    'felipe': ['rafa', 'gabriela', 'sonia', 'adilson'],
    'rafa': ['ugo', 'victor'],
    'gabriela': ['mayrane'],
    'sonia': ['amelia', 'celi'],
    'adilson': ['ralmon'],
    'ugo': [],
    'victor': [],
    'mayrane': [],
    'amelia': [],
    'celi': [],
    'ralmon': [],
}

# condição para achar o vendedor de manga (no caso, é a primeira pessoa que achar que o nome termina com a letra i)
def pessoa_e_vendedor(nome):
    return nome[-1] == 'i'


def pesquisa_grafo(nome):
    # cria uma fila vazia
    fila_pesquisa = deque()
    # coloca na fila os amigos diretos de 'nome' (se o nome for Felipe, entram Rafa, Gabriela, Sonia e Adilson)
    fila_pesquisa += grafo[nome]
    # cria uma lista para anotar quem já foi testado e não quer testar a mesma pessoa de novo. Isso evita loopings
    verificadas = []

    # enquanto tiver alguém na lista, o loop continua
    while fila_pesquisa:
        pessoa = fila_pesquisa.popleft() # tira o primeiro nome da lista e o define na variável pessoa
        if not pessoa in verificadas: # se a pessoa não está em verificadas
            if pessoa_e_vendedor(pessoa): # se a pessoa é o vendedor de mangas (termina com a letra i) retorna verdadeiro e printa que ela é o vendedor
                print(f'{pessoa} é um(a) vendedor(a) de manga!')
                return True
            else: # se não for a vendedora, adiciona os conhecidos dela na fila de pesquisa e adiciona o nome da pessoa na lista de verificados
                fila_pesquisa += grafo[pessoa]
                verificadas.append(pessoa)
    print('Nenhuma das pessoas vende manga!')
    return False # se nenhuma for a vendedora, retorna falso

pesquisa_grafo('felipe')


    