import pandas as pd
import random


### Criando um arquivo excel aqui como quem nao quer nada.

## alunos_nono_a = [f"Aluno_A_{i+1}" for i in range(10)]
## alunos_nono_b = [f"Aluno_B_{i+1}" for i in range(10)]
## 
## notas_a = [round(random.uniform(0, 10), 2) for _ in range(10)]
## notas_b = [round(random.uniform(0, 10), 2) for _ in range(10)]
## 
## 
## dados = {
##     'Aluno': alunos_nono_a + alunos_nono_b,
##     'Turma': ['Nono-A'] * 10 + ['Nono-B'] * 10,
##     'Nota': notas_a + notas_b
## }
## 
## df = pd.DataFrame(dados)
## df.to_excel('notas_alunos.xlsx', index=False)
## print(df)

df_notas = pd.read_excel('/Users/lucasarruda/Study/MyProjects/notasAlunos/notas_alunos.xlsx')
df_notas_a = df_notas[df_notas['Turma'] == 'Nono-A']

df_notas_b = df_notas[df_notas['Turma'] == 'Nono-B']


#qual nota eh maior da turma A ou B?
media_a = df_notas_a['Nota'].mean()
media_b = df_notas_b['Nota'].mean()

if media_a > media_b:
    print("A turma A tem a maior média.")
elif media_b > media_a:
    print("A turma B tem a maior média.")
else:
    print("As turmas A e B têm a mesma média.")

# melhor aluno da turma A
melhor_aluno_a = df_notas_a.loc[df_notas_a['Nota'].idxmax()]['Aluno']
print(f"O melhor aluno da turma A é: {melhor_aluno_a}")

# melhor aluno da turma B
melhor_aluno_b = df_notas_b.loc[df_notas_b['Nota'].idxmax()]['Aluno']
print(f"O melhor aluno da turma B é: {melhor_aluno_b}")


if melhor_aluno_a == melhor_aluno_b:
    print("Ambos alunos contem a mesma nota maxima.")
elif melhor_aluno_a > melhor_aluno_b:
    nota_aluno_a = df_notas_b.loc[df_notas_a['Nota'].idxmax()]['Nota']
    print(f"O melhor aluno com a maior nota pertence a turma A. {nota_aluno_a}")
else:
    nota_aluno_b = df_notas_b.loc[df_notas_b['Nota'].idxmax()]['Nota']
    print(f"O melhor aluno com a maior nota pertence a turma B. {nota_aluno_b}")


alunos_reprovados_a = df_notas_a[df_notas_a['Nota'] < 5]['Aluno'].tolist()
alunos_reprovados_b = df_notas_b[df_notas_b['Nota'] < 5]['Aluno'].tolist()


print(f"Alunos reprovados da turma A: {', '.join(alunos_reprovados_a)}")
print(f"Alunos reprovados da turma B: {', '.join(alunos_reprovados_b)}")