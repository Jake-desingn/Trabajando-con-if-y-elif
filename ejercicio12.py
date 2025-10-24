a = float(input("Primer número: "))
b = float(input("Segundo número: "))
c = float(input("Tercer número: "))
positivos = sum(x > 0 for x in [a, b, c])
negativos = sum(x < 0 for x in [a, b, c])
ceros = sum(x == 0 for x in [a, b, c])
if ceros > 0:
    print("Hay ceros")
if positivos == 3:
    print("Todos positivos")
elif negativos == 3:
    print("Todos negativos")
else:
    print("Mixtos")