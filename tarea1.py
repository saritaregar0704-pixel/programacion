#(0 °C × 9/5) + 32 = 32 °F     
"""
pasos para solucionar un problema 
1. entender el problema, tener claras entradas y salidas
2. anotar pasos como comentarios
3. escribir la solucion de cada comentario
4. siempre probar
problema 1:
1. Solicitar al usuario los grados centigrados
2. Aplicar la formula para hallar los grados fahrenheit
3. imprimir respuesta

"""
"""     
print("programa para pasar de grados centigrados a fahrenheit")
print("Diga los grados centigrados")
centigrados=int(input())          
fahrenheit=centigrados*(9/5)+32
print("Los grados fahrenheit son", fahrenheit)
"""

"""
Problema 2
entradas:
1. subtotal de factura
salidas:
1. valor del iva correspondiente a la factura
2. total de la factura

Pasos
1.solicitar subtotal de factura
2.multplicar por 19% para sacar el iva
3.sumar resultado al subtotal de factura
4.imprimir respuesta  

"""
"""
subtotal=int(input("ingrese el subtotal"))
valor_iva=subtotal*0.19
total_factura=subtotal+valor_iva
print("El valor del iva es",valor_iva)
print("El valor total de la factura es",total_factura)


"""
"""
Problema 3
entradas:
1.radio 1
2.radio 2
salidas:
1.Area
2.promedio

Pasos
1.solicitar radio 1
2.solicitar radio 2
3. hallar area radio 1
4.hallar area radio 2
5.hallar promedio
4.imprimir respuesta  
"""
"""
print("Programa para calcular el promedio del area de dos circunferencias")
print("Diga el radio de la primera circuferencia")
primer_radio=float(input())
print("Diga el radio de la segunda circuferencia")
segundo_radio=float(input())
primer_area=3.1416*primer_radio**2
segunda_area=3.1416*segundo_radio**2
promedio=(primer_area+segunda_area)/2
print("El promedio del area de las dos circunferencias es",promedio")
      """

print("Programa para calcular el promedio del area de dos circunferencias")
print("Diga el radio de la primera circunferencia")
primer_radio=float(input())
print("Diga el radio de la segunda circunferencia")
segundo_radio=float(input())

