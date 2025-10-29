# Crie um programa que inclua uma função chamada somaImposto
# Essa  função deve receber dois parâmetros: taxaImposto, 
# que representa a porcentagem do imposto sobre vendas, e custo,
# que é o valor do item antes da aplicação do imposto.
# A função deve calcular o valor do imposto a partir da taxa fornecida 
# e adicionar esse valor ao custo inicial, retornando o novo custo
# ja com o imposto íncluido.

def somaImposto():
    taxaImposto = int(input("Escreva o Valor do Imposto: "))
    custo = int(input("Digite o custo: "))

    somaImposto =  taxaImposto + custo 

    print(f"A soma do imposto é igual a R$ {somaImposto}") 

somaImposto()
