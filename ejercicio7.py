dia = int(input("Ingresa un número del 1 al 7: "))
dias = {2:"Lunes", 3:"Martes", 4:"Miércoles", 5:"Jueves", 6:"Viernes", 7:"Sábado", 1:"Domingo"}
print(dias.get(dia, "Número inválido"))