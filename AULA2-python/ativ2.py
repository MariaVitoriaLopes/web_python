import math

inicio=int(input("digite o início do intervalo:"))
fim=int(input("digite o fim do intervalo:"))

n=inicio
quantidadePrimos=0
maiorPrimo=None
menorPrimo=None

def eh_primo(num):
    if num <=1 :
        return False
    for i in range(2, int(math.sqrt(num))+1):
        if num % i == 0:
            return False
    
    return True


while n <=fim:
    if eh_primo(n):
        quantidadePrimos= quantidadePrimos+1
        maiorPrimo=n
        if menorPrimo is None:
            menorPrimo=n 
    n+=1

print("=Resultados=")
print(f"quantidade de primos:{quantidadePrimos}")
print(f"maior primo:{maiorPrimo}")
print(f"menor primo:{menorPrimo}")

    



