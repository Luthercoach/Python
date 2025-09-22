# no borres esta línea (ajústalo si tu plataforma lo requiere)
from evaluate import cadena_1, cadena_2

# completa el ejercicio
len1 = len(cadena_1)
len2 = len(cadena_2)

if len1 > len2:
    resultado = 1
elif len1 < len2:
    resultado = 2
else:
    resultado = 0
print(resultado)
