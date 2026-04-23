acumulador_1=0
acumulador_2=0

print("=== CLIENTE 1 ===")
comida_1=input("¿Quieres comida? (si/no): ")
if comida_1=="si":
    tamano_1=input("¿Qué tamaño? (chico/mediano/grande): ")
    if tamano_1=="chico":
        acumulador_1 = acumulador_1 + 1500
    elif tamano_1=="mediano":
        acumulador_1 = acumulador_1 + 2500
    elif tamano_1=="grande":
        acumulador_1 = acumulador_1 + 3500
    else:
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")
        acumulador_1 = acumulador_1 + 2500

bebida_1=input("¿Desea agregar bebida? (si/no): ")
if bebida_1=="si":
    preferencia_1=input("¿La quiere fría o caliente?: ")
    if preferencia_1=="fría":
        acumulador_1 = acumulador_1 + 800
    elif preferencia_1=="caliente":
        acumulador_1 = acumulador_1 + 1000
    else:
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")
        acumulador_1 = acumulador_1 + 800

print("=== CLIENTE 2 ===")
comida_2=input("¿Quieres comida? (si/no): ")
if comida_2=="si":
    tamano_2=input("¿Qué tamaño quiere? chico ($1500), mediano ($2500) o grande ($3500): ")
    if tamano_2=="chico":
        acumulador_2 = acumulador_2 + 1500
    elif tamano_2=="mediano":
        acumulador_2 = acumulador_2 + 2500
    elif tamano_2=="grande":
        acumulador_2 = acumulador_2 + 3500
    else:
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")
        acumulador_2 = acumulador_2 + 2500

bebida_2=input("¿Desea agregar bebida? (si/no): ")
if bebida_2=="si":
    preferencia_2=input("¿La quiere fría o caliente?: ") 
    if preferencia_2=="fría":
        acumulador_2 = acumulador_2 + 800
    elif preferencia_2=="caliente":
        acumulador_2 = acumulador_2 + 1000
    else:
        print("Advertencia: tipo no reconocido, se cobra precio estándar.")
        acumulador_2 = acumulador_2 + 800

print(f"""=== TOTAL DEL TURNO ===
Total: ${acumulador_1+acumulador_2}
""")

if acumulador_1 + acumulador_2 >= 8000:
    print("¡Turno de alto consumo! Total supera los $8000.")