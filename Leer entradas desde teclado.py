# Leer entradas desde teclado
nombre = input().strip()
apellido = input().strip()
edad = int(input())
numero_magico = float(input())

# Calcular y construir la cadena final
resultado = edad * numero_magico
cadena_final = f"{nombre} {apellido}: Tu número de la suerte es el {resultado}"

# Mostrar resultado
print(cadena_final)
