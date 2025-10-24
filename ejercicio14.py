calif = float(input("Calificación (0-100): "))
if calif >= 90:
    letra = "A"
elif calif >= 80:
    letra = "B"
elif calif >= 70:
    letra = "C"
elif calif >= 60:
    letra = "D"
else:
    letra = "F"
print("Calificación:", letra)