def soma(a,b):
    return a + b
def sub(a,b):
        return a - b
def mult(a,b):
            return a * b 
def div(a,b):
            if b != 0:
                return a / b
            else:
                return "Erro: Divisão por zero!"

while True: 
    print("****Bem Vindo a Calculadora!****")
    print("1º Soma")
    print("2º Subtração")
    print("3º Multiplicação")
    print("4º Divisão")
    print("5º Sair do Programa")

    opcao = int(input("Escolha uma opção"))

    if opcao == 5:
        print("Saindo do Programa.")
        break

if opcao >= 1 and opcao <=4:

    a = float(input("Digite seu primeiro número: "))
    b = float(input("Digite o segundo número: "))

resultado = None

if opcao == "1":
    resultado = soma(a,b)

elif opcao == "2": 
    resultado = sub(a,b)

elif opcao == "3":
    resultado = mult(a,b)

elif opcao == "4":
    resultado = div(a,b)

print(f"O resultado da sua conta foi: {resultado}")
