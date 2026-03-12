print("Olá, mundo!")
print(2 + 3)
# Este é um comentário 
print("Python é divertido!")  # Comentário após um comando 
nome = "Alice"
idade = 25
altura = 1.68 
print(nome, idade, altura)
nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")
print("Olá", nome, "você tem", idade, "anos")
idade = int(input("Digite sua idade: "))  # converte string para inteiro
altura = float(input("Digite sua altura: "))  # converte string para float
print(type(idade))  # <class 'int'> 
print(type(altura))  # <class 'float'> 
idade = int(input("Digite sua idade: "))

if idade >= 18:
    print("Você é maior de idade")
else:
    print("Você é menor de idade")
    contador = 0 

while contador < 5:
    print("Contador:", contador)
    contador += 1  # soma 1 a cada loop 

for i in range(5):  # de 0 a 4
    print("Número:", i)

nomes = ["Alice", "Bob", "Carol"]
for nome in nomes:
    print("Olá", nome)
    