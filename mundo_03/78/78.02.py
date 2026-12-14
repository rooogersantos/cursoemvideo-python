# Faça um programa que leia 5 valores numéricos e guarde-os em uma lista. No final, mostre qual foi o maior e o menor valor digitado e as suas respectivas posições na lista.



# Cria uma lista vazia para armazenar os valores digitados pelo usuário
lista = []

# Imprime uma linha com 65 caracteres "="
print('=' * 65)

# Repete o bloco de código 5 vezes
# A variável "a" vai assumir os valores 0, 1, 2, 3 e 4
for a in range(0, 5):

    # Pede um número inteiro ao usuário e adiciona esse número ao final da lista
    # a + 1 é usado apenas para mostrar a posição começando em 1 para o usuário
    lista.append(int(input(f'Digite um valor na posição {a+1}: ')))

    # Verifica se este é o primeiro número digitado
    if a == 0:

        # Como é o primeiro valor, ele é considerado inicialmente
        # tanto o maior quanto o menor valor
        maior = menor = lista[a]

    # Se não for o primeiro valor digitado
    else:

        # Verifica se o valor atual é menor ou igual ao menor valor encontrado
        if lista[a] <= menor:

            # Se for, atualiza a variável "menor"
            menor = lista[a]

        # Verifica se o valor atual é maior que o maior valor encontrado
        if lista[a] > maior:

            # Se for, atualiza a variável "maior"
            maior = lista[a]

# Imprime uma linha com 65 caracteres "-"
print('-' * 65)


# Exibe a mensagem informando os valores digitados
# "end=''" impede que o print pule para a próxima linha
print(f'Você digitou os valores: ', end='')

# Percorre todos os índices da lista
# len(lista) retorna a quantidade de elementos existentes na lista
for b in range(0, len(lista)):

    # Verifica se o índice atual NÃO é o último índice da lista
    if b < (len(lista)-1):

        # Exibe o valor atual seguido de uma vírgula
        # end='' mantém o próximo print na mesma linha
        print(f'{lista[b]}, ', end='')

    # Verifica se o índice atual é o último índice da lista
    if b == (len(lista)-1):

        # Exibe o último valor começando com "e"
        # Exemplo: 10, 20, 30, 40 e 50.
        print(f'e {lista[b]}.', end='')


# '\n' representa uma quebra de linha
# end='' impede que o print adicione outra quebra de linha
print('\n', end='')


# Imprime uma linha com 65 caracteres "-"
print('-' * 65)


# Mostra o menor valor encontrado
# end='' mantém o próximo print na mesma linha
print(f'O menor valor digitado foi {menor}, na(s) posição(ões) ', end='')


# enumerate() percorre a lista fornecendo:
# i = índice/posição do elemento
# v = valor armazenado naquela posição
for i, v in enumerate(lista):

    # Verifica se o valor atual é igual ao menor valor encontrado
    if v == menor:

        # Exibe o índice onde o menor valor foi encontrado
        # O "..." é apenas uma forma de separar visualmente as posições
        print(f'{i}... ', end='')


# "\n" faz o print começar uma nova linha
# Mostra o maior valor encontrado
print(f'\nO maior valor digitado foi {maior}, na(s) posição(ões) ', end='')


# Percorre novamente a lista
# i representa o índice e v representa o valor
for i, v in enumerate(lista):

    # Verifica se o valor atual é igual ao maior valor encontrado
    if v == maior:

        # Exibe o índice onde o maior valor foi encontrado
        print(f'{i}... ', end='')


# Imprime uma linha vazia para organizar a saída
print('')


# Imprime uma linha com 65 caracteres "="
print('=' * 65)