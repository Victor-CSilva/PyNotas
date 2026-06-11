import numpy as np
import random
import csv

def geraraluno(j):
  nome = 'aluno' + j
  nota = [round(random.uniform(0, 10), 2) for _ in range(3)]
  aluno = [nome] + nota
  return aluno

nomes = np.array([
    'Ana',
    'Bruno',
    'Carlos',
    'Duda',
    'Eduardo',
    'Fernanda'
])

notas = np.array([
    [8.0, 7.5, 9.0],
    [6.0, 5.5, 7.0],
    [9.0, 8.5, 9.5],
    [4.0, 6.0, 5.0],
    [7.0, 7.0, 7.0],
    [5.0, 4.5, 6.0]
])

with open('dadosalunos.csv', 'w', newline='') as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(['Nome', 'Nota1', 'Nota2', 'Nota3'])  # cabeçalho
    for i, nome in enumerate(nomes):
      writer.writerow([nomes[i]] + list(notas[i]))
    i += 1
    while i <= 500:
      j = str(i)
      aluno = geraraluno(j)
      writer.writerow(aluno)
      i += 1
      
