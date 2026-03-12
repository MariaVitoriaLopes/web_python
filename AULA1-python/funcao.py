def saudacao(nome):
   print(f"Olá, {nome}")

saudacao("Eliane")

def soma(a, b):
   return a + b

resultado = soma(5, 3)
print(resultado)

def saudacao(nome, mensagem="Bem-vindo"):
  print(f"{mensagem}, {nome}")


x = 10  # global

def teste():
   x = 5  # local
   print(x)

teste()
print(x)