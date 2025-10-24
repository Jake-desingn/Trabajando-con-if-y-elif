peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))
imc = peso / (altura ** 2)
if imc < 18.5:
    cat = "Bajo peso"
elif imc <= 24.9:
    cat = "Normal"
elif imc <= 29.9:
    cat = "Sobrepeso"
else:
    cat = "Obesidad"
print(f"IMC: {imc:.2f}, Categoría: {cat}")