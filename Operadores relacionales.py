# operadores_relacionales.py

try:
    # En la plataforma del ejercicio, este import sí existe.
    from evaluate import expresiones
except ModuleNotFoundError:
    # Fallback local para poder ejecutar en tu PC
    expresiones = [False == True, 10 >= 2*4, 33/3 == 11, True > False, True*5 == 2.5*2]

# Calcula True/False preservando el orden
resultados = [bool(expr) for expr in expresiones]

if __name__ == "__main__":
    print(resultados)
