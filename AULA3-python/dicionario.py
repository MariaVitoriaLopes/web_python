aluno={
    'id' : '0001',
    'nome' : 'mary',
}
aluno['curso']='dsm'
del aluno['curso']
# del aluno

aluno.update({'nome': 'caio martins'})

if 'id' in aluno:
    print('encontrado!')

print(aluno)

print(aluno['nome'])


print(aluno.values())

print(aluno.keys())

print(aluno.items())

for chave,valor in aluno.items():
    print(f"{chave}-{valor}")


alunos={
    'aluno1': {
        'id' : '0001',
        'nome' : 'mary',
    },
     'aluno2': {
        'id' : '0002',
        'nome' : 'maria',
    },
     'aluno3': {
        'id' : '0003',
        'nome' : 'mary jane',
    }
    
}
print(alunos['aluno1']['nome'])