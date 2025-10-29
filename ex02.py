N = int(input("Adicione um número inteiro positivo: "))

if N <= 0:
    print("Errado. Digite um número positivo.")
else:
    soma = 0
    
    for i in range(N):
        numero = float(input(f"Digite o {i+1} número: "))
        soma += numero
    
    media = soma / N
    print(f"A média aritmética dos números digitados é: {media}")