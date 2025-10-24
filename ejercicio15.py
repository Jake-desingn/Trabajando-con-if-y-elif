a = float(input("Longitud 1: "))
b = float(input("Longitud 2: "))
c = float(input("Longitud 3: "))
if a + b > c and a + c > b and b + c > a:
    print("Pueden formar un triángulo")
else:
    print("No pueden formar un triángulo")