precio = float(input("Precio del producto: "))
if precio < 50:
    desc = 0
elif precio <= 100:
    desc = 0.05
else:
    desc = 0.10
total = precio * (1 - desc)
print(f"Descuento: {desc*100:.0f}%, Total: ${total:.2f}")