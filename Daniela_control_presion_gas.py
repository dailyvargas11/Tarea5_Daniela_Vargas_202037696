#Módulo de control de presión en red de gas natural (Transductor XMLP010BC71F)

# Daily Daniela Vargas Ospina
# Asignatura: Lenguajes Interpretados - Tarea 2 (Integración Tarea 5)

LECTURAS_PRESION = [1.5, 1.8, 2.0, 2.5, 3.0, 4.0, 4.5, 4.8, 5.2, 5.8]
LIMITE_LECTURAS = 10


def monitorear_presion(lecturas: list[float]) -> None:
    """Evalúa las lecturas de presión y ejecuta la acción de control."""
    contador = 0

    while contador < LIMITE_LECTURAS and contador < len(lecturas):
        presion = lecturas[contador]
        print(f"\nLectura {contador + 1}: {presion:.1f} Bar")

        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: Inyectando presión a la red")
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
        else:
            print("Acción: Purga de emergencia abierta")

        contador += 1

    if contador == LIMITE_LECTURAS:
        print("\nSe completaron las 10 lecturas.")

    print("Monitoreo finalizado.")


if __name__ == "__main__":
    monitorear_presion(LECTURAS_PRESION)