# recursão: uma função a chama de novo para um looping, até ela chegar à condição de parada
def counting(num):
    if num >= 0:
        print(num)
        counting(num - 1)
    else:
        print('ACABOU A CONTAGEM!')

# pilha de chamadas: a função executa, aí no meio chama outra função, que se empilha por cima, até terminar. Quando termina, sai da pilha e continua a anterior. Aí entra outra e repete o processo
def sauda(nome):
    print(f'Olá, {nome}!')
    sauda2(nome)
    print('Preparando para dizer tchau...')
    tchau(nome)

def sauda2(nome):
    print(f'Como vai, {nome}?')

def tchau(nome):
    print(f'Ok, tchau {nome}!')

# pilha de chamadas com recursão: junta os dois recursos anteriores
def fat(x):
    if x == 1:
        return 1
    else:
        return x * fat(x - 1)

# exercício 1 de recursão: soma do número 1 até o número designado
def soma(n):
    if n == 1:
        return 1
    else:
        return n + soma(n - 1)

# exercício 2: resultado de base e expoente sem utilizar **, só usando recursão
def potencia(base, expoente):
    if expoente == 0:
        return 1
    else:
        return base * potencia(base, expoente - 1)
        

print(potencia(5, 3))
