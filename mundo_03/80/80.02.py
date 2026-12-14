# Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()).
# No final, mostre a lista ordenada na tela.



# Cria uma lista vazia que será utilizada para armazenar os números digitados.
lista04 = []

# Imprime uma linha com 65 sinais de igual para criar uma separação visual no programa.
print('=' * 65)


# Inicia um laço de repetição que será executado 5 vezes.
# A variável 'i' receberá os valores 0, 1, 2, 3 e 4.
for i in range(0, 5):

    # Solicita que o usuário digite um número inteiro.
    # O valor digitado é convertido para inteiro usando int()
    # e armazenado na variável 'num04'.
    num04 = int(input('Digite um número: '))


    # Verifica duas possibilidades:
    #
    # 1ª possibilidade: i == 0
    # Significa que este é o primeiro número digitado.
    #
    # 2ª possibilidade: num04 > lista04[-1]
    # Verifica se o número digitado é maior que o último número
    # que já está armazenado na lista.
    #
    # O operador 'or' significa "ou".
    # Portanto, se qualquer uma das duas condições for verdadeira,
    # o número será colocado no final da lista.
    if i == 0 or num04 > lista04[-1]:

        # Adiciona o número no final da lista.
        lista04.append(num04)

        # Informa ao usuário que o número foi colocado no final da lista.
        print('Adicionado ao final da lista!')

        # Imprime uma linha de separação.
        print('-' * 65)


    # Se a condição anterior for falsa, significa que o número
    # não deve ser colocado no final da lista.
    # Portanto, será necessário procurar a posição correta
    # para inseri-lo.
    else:

        # Cria uma variável chamada 'pos' e começa com o valor 0.
        # Ela será utilizada para percorrer as posições da lista.
        pos = 0

        # Enquanto 'pos' for menor que a quantidade de elementos
        # existentes na lista, o laço continuará sendo executado.
        while pos < len(lista04):

            # Verifica se o número digitado é menor ou igual
            # ao valor que está na posição atual da lista.
            #
            # Se for, significa que encontramos a posição correta
            # onde o novo número deve ser inserido.
            if num04 <= lista04[pos]:

                # Insere o número digitado na posição indicada
                # pela variável 'pos'.
                #
                # O método insert() desloca os elementos que já estavam
                # nessa posição e nas posições seguintes para a direita.
                lista04.insert(pos, num04)

                # Mostra ao usuário em qual posição o número foi inserido.
                #
                # Como as posições das listas começam em 0,
                # usamos pos + 1 para mostrar a posição começando em 1.
                print(f'Adicionado na {pos+1}ª posição da lista!')

                # Imprime uma linha de separação.
                print('-' * 65)

                # Encerra imediatamente o laço while,
                # pois o número já foi inserido na posição correta.
                break

            # Se o número digitado não for menor ou igual ao valor
            # encontrado na posição atual, aumenta 'pos' em 1.
            #
            # Assim, o programa passa para a próxima posição da lista
            # para continuar procurando onde inserir o número.
            pos += 1


# Informa que o processo de inserção dos 5 números terminou.
print('Processo encerrado!')

# Imprime uma linha de separação.
print('=' * 65)

# Exibe todos os números armazenados na lista.
#
# Como os números foram inseridos diretamente em suas posições corretas,
# a lista já estará organizada em ordem crescente.
print(f'Os valores digitados em ordem crescente são: {lista04}')

# Imprime uma última linha de separação.
print('=' * 65)