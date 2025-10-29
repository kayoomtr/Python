x = 10
def funcao():
    #Variavel local
    y = 5
    print(f"Dentro da função - x:{x}, y: {y}")

    return y
y = funcao()
funcao()
# A variável y não  está disponível
print(f"Fora da função - x: {x}")
# A variável y não está disponível
print(f"Fora da função - x: {x}")
print(f"y: {y}")
# Erro: nome y não está definido
