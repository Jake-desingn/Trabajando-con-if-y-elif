salario = float(input("Ingresa tu salario mensual: "))
if salario < 10000:
    impuesto = 0
elif salario <= 30000:
    impuesto = 0.10
else:
    impuesto = 0.20
monto = salario * impuesto
print(f"Impuesto: {impuesto*100:.0f}%, Monto: ${monto:.2f}")