class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        return f"Olá, meu nome é {self.nome}"
    
p1 = Pessoa("Ana", 20)

print(p1.nome)
print(p1.apresentar())

p1 = Pessoa("Ana", 20)


class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Produto:
    imposto = 0.2

    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        self.saldo -= valor

class Animal:
    def falar(self):
        print("Som genérico")

class Cachorro(Animal):
    def falar(self):
        print("Latido")

class Funcionario(Pessoa):
    def __init__(self, nome, idade, salario):
        super().__init__(nome, idade)
        self.salario = salario


class Pessoa:
    def __init__(self, nome):
        self.nome = nome

    def __str__(self):
        return self.nome