import csv
import numpy as np

aprovados = []
recuperacao = []
reprovados = []

notas = np.empty((0, 3))

nomes = np.array([
])

with open('dadosalunos.csv', 'r') as arquivo:
  lista = csv.reader(arquivo)
  next(lista)
  for linha in lista:
    nomes = np.append(nomes, linha[0])
    notas = np.vstack([notas, [float(item) for item in linha[1:]]])

print('Média dos estudantes: ')
for i, nome in enumerate(nomes):
  media = notas[i].mean()
  print(f'{nome}: {media:.2f}')
  if media >= 7:
    aprovados.append(nome)
  elif media >= 5 and media < 7:
    recuperacao.append(nome)
  else:
    reprovados.append(nome)

print('\nMédia das Avaliações: ')
print(f'Avaliação 1: {notas.mean(axis=0)[0]:.2f}')
print(f'Avaliação 2: {notas.mean(axis=0)[1]:.2f}')
print(f'Avaliação 3: {notas.mean(axis=0)[2]:.2f}')
print(f'\nMédia geral das avaliações: {notas.mean():.2f}')

if not aprovados:
  resultado = 'nenhum estudante'
  aprovados.append(resultado)
if not recuperacao:
  resultado = 'nenhum estudante'
  recuperacao.append(resultado)
if not reprovados:
  resultado = 'nenhum estudante'
  reprovados.append(resultado)

aprovados = ", ".join(aprovados)
recuperacao = ", ".join(recuperacao)
reprovados = ", ".join(reprovados)

print(f'\nAprovados: {aprovados}')
print(f'Recuperação: {recuperacao}')
print(f'Reprovados: {reprovados}')