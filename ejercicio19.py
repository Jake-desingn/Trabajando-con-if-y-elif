hora = int(input("Hora (0-23): "))
if 0 <= hora <= 5:
    print("Madrugada")
elif 6 <= hora <= 11:
    print("Mañana")
elif 12 <= hora <= 17:
    print("Tarde")
elif 18 <= hora <= 23:
    print("Noche")
else:
    print("Hora inválida")