# Implemente uma função que receba uma lista de números e 
# retorne o maior valor dessa lista.

# LISTA CORRIGIDA
def maior_valor(lista):
    if not lista:
        return "Lista VAZIA!"
    
    maior = lista[0]
    for numero in lista:
        if numero > maior:
            maior = numero
    return maior

# Entrada de dados
entrada = input("Digite os números separados por espaço: ")

# Converte a string digitada em uma lista de números
lista_numeros = [int(x) for x in entrada.split()]

# Chama a função e exibe o resultado
print(f"O maior número da lista é {maior_valor(lista_numeros)}")
