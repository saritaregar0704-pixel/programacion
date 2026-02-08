print("Programa para calcular el promedio del area de dos circunferencias")

print("Diga el radio de la primera circunferencia")
primer_radio = float(input())

print("Diga el radio de la segunda circunferencia")
segundo_radio = float(input())

primer_area = 3.1416 * primer_radio ** 2
segunda_area = 3.1416 * segundo_radio ** 2

promedio = (primer_area + segunda_area) / 2
print("El promedio del area de las dos circunferencias es", promedio)
