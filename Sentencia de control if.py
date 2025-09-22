x = float(input("Dame un número: "))

if x > 10:              # abre bloque
    print("Mayor a 10") # ← dentro del if
elif x == 10:           # mismo nivel que if → el bloque anterior terminó
    print("Igual a 10")
else:                   # mismo nivel que if → el bloque elif terminó
    print("Menor a 10") # ← dentro del else

print("Sigo aquí")      # mismo nivel que if → fuera del if/elif/else
