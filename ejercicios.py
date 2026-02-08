'''
Recorderis:
Tipos de datos:
- int 1, 2, 3
- float 1.2, 335.6565
- string "blah blah blah"
- boolean True y False

Operaciones:
- Aritmeticas: +, -, *, /, **, %
- Comparacion: >, <, ==, <=, >=
- Logicas: AND, OR, NOT

Condicionales: if, elif, else
'''

'''
- Leer y entender el problema
- Definir entrada y salidas
- Dividir el problema en pasos pequeños (Anotarlos como comentarios)
    - Definir el orden
    - Definir las operaciones necesarias
- Escribir el codigo
    - Verificar que las variables tienen nombre claro
- Probar
- Si algo no funciona:
    - Leer el error sin panico
    - Agregar prints en paso a paso a ver donde se rompe
    - Cambiar una a una las cosas que estan fallando
- Despues que funcione pensar si es posible hacer el codigo mas claro
- (PARA PENSAR)Pensar que pasa en casos extremos (vacio,0, negativos, tipo de dato equivocado)
'''

"""
1. el programa recibe el número de panes y gansitos que se comío
2. si se come uno de los dos bien
3. si se come ambos "Camila deje de comer basura"
4. Si no se come ninguno "Camila coma"
"""

print("Ponga el número de panes y de gansitos que se comío")

# Leer variables de entrada
pan=int(input("panes"))
gansitos=int(input("gansitos"))

# Operaciones Condiciones
# Si se come un pan OR un gansito Yami se pone feliz
if (pan > 0) or (gansitos > 0):
    print("Yami sonrie feliz")
    
# Si se come un pan AND un gansito Yami le dice ya no mas Cami
elif (pan > 0) and (gansitos > 0):
    print("Yami: Ya no más Cami")
# Si no se come ni un pan ni un gansito Yami le dice Camila a comer
else:
    print("Yami: CAMILA BAJE A COMER YAAA, Cami dice: Ya voyyyyy")
