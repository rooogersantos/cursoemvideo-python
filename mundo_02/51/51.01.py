# Desenvolva um programa que leia o primeiro termo e a razão de uma PA. No final mostre os primeiros 10 termos dessa progressão.

primeiro1 = int(input('Digite o primeiro número da PA: '))
razao1 = int(input('Digite a razão da PA: '))
decimo1 = primeiro1 + (10 - 1) * razao1

for n in range (primeiro1, decimo1 + razao1, razao1):
  print(f'{n}', end=' - ')
print(f'FIM')