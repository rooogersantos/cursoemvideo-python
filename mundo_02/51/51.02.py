# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final mostre os primeiros 10 termos dessa progressão.

primeiro2 = int(input('Digite o primeiro número da PA: '))
razao2 = int(input('Digite a razão da PA: '))
decimo2 = primeiro2 + (10 - 1) * razao2

for n in range (primeiro2, decimo2, razao2):
  print(f'{n}', end=' - ')
print(f'{decimo2 + razao2}')