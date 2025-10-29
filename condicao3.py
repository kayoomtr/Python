dia = input("Digite o dia da semana: ").strip().lower()

if dia == "sábado" or dia == "sabado" or dia == "domingo":
    print("Fim de semana!")
elif dia == "segunda-feira" or dia == "segunda":
    print("Início da semana.")
else:
    print("Dia útil")
