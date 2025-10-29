print("*" *35)
print("**Bem-Vindo(a) ao Jogo da Forca!**")
print("*" *35)

palavra_secreta = "Vasco"
letras_acertadas = ['_', '_', '_', '_', '_']

enforcou = False
acertou = False
erros = 0

while(not acertou and not enforcou):
    chute = input("Qual letra deseja adivinhar?")

    if (chute in palavra_secreta):
        posicao = 0
        for letra in palavra_secreta:
            if(chute.upper() == letra.upper()):
                letras_acertadas[posicao] = letra
            posicao = posicao + 1
    else:
        erros += 1
    enforcou = erros == 7 #se o n° de erros for igual a 7, enforcou
    acertou = '_' not in letras_acertadas
    print(letras_acertadas)
if acertou:
    print("Você ganhou!!")
else:
    print("Você perdeu.")

print("Fim de jogo!")
     