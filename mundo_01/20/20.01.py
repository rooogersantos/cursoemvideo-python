# 20. O mesmo professor quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

import random

alunos3 = ['Grupo 1', 'Grupo 2', 'Grupo 3', 'Grupo 4']

random.shuffle(alunos3)

print(f'A ordem de apresentação dos grupos ficou assim:{alunos3}!')