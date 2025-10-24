angulo = float(input("Ingresa el ángulo en grados: "))
if angulo < 90:
    print("Ángulo agudo")
elif angulo == 90:
    print("Ángulo recto")
elif angulo < 180:
    print("Ángulo obtuso")
elif angulo == 180:
    print("Ángulo llano")
else:
    print("Ángulo inválido")