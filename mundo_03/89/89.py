# Crie um programa que leia nome e duas notas de vários alunos e guarde tudo em uma lista composta. No final, mostre um boletim contendo a média de cada um e permita que o usuário possa mostrar as notas de cada aluno individualmente.

lista_completa = []
contador = 0

while True:

    lista_aluno = []

    print('=' * 60 )
    nome = input('Informe o nome do estudante: ').upper().strip()
    lista_aluno.append(nome)
    nota01 = float(input("Informe a primeira nota: "))
    lista_aluno.append(nota01)
    nota02 = float(input("Informe a segunda nota: "))
    lista_aluno.append(nota02)
    lista_completa.append(lista_aluno)
    contador += 1

    print('-' * 60 )
    continuar = str(input('Deseja cadastrar mais alunos e notas? [S/N]: ')).upper().strip()
    while continuar not in 'SN':
        print('Resposta Inválida!')
        continuar = str(input('Deseja cadastrar mais alunos e notas? [S/N]: ')).upper().strip()
    if continuar == 'N':
        break

print('=' * 60 )
print(f"{'MÉDIAS DOS ALUNOS':^30}")
print('=' * 60 )
print(f"{'Nº': <4}| {'NOME': <12}| {'MÉDIA': >5}")
print(f"{'-' *4}|{'-' *13}|{'-' *6}")
for a in range(0, contador):
        print(f'{a+1: <4}| {lista_completa[a][0]: <12}| {((lista_completa[a][1]+lista_completa[a][2])/2): >5.2f}')
print('=' * 60 )

while True:
    continuar = str(input('Deseja consultar os dados de algum aluno [S/N]: ')).upper().strip()
    while continuar not in 'SN':
        print('Resposta Inválida!')
        continuar = str(input('Deseja consultar os dados de algum aluno [S/N]: ')).upper().strip()
    if continuar == 'N':
        print('=' * 60 )
        break
    print('-' * 60 )
    codigo_aluno = int(input('Digite o código do aluno: '))
    if codigo_aluno - 1 >= contador:
        print('-' * 60 )
        print('Não existe aluno cadastrado neste código!')
    else:
        codigo_aluno = codigo_aluno - 1
        print('-' * 60 )
        print(f'Notas de {lista_completa[codigo_aluno][0]}: {lista_completa[codigo_aluno][1]} e {lista_completa[codigo_aluno][2]}')
        print('-' * 60 )
print('PROCESSO ENCERRADO!')
print('=' * 60 )