# Daily Daniela Vargas Ospina
# 
# #Script de Consulta Segura para Mapa de Memoria (Sensor BME680)
# Asignatura: Lenguajes Interpretados - Tarea 3

# Diccionario Anidado Limpio y Corregido
mapa_bme680 = {
    "0x60": {
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

MAX_INTENTOS = 3
intentos = 0

print("==================================================")
print(" SISTEMA DE CONSULTA DE MEMORIA SENSOR BME680")
print("==================================================")

while intentos < MAX_INTENTOS:
    print(f"\n[Intento {intentos + 1} de {MAX_INTENTOS}]")
    direccion = input("Ingrese la dirección hexadecimal del registro (ej. 0x60): ").strip()
    
    # Uso del método seguro .get() para evitar KeyErrors desbordantes
    registro_encontrado = mapa_bme680.get(direccion)
    
    if registro_encontrado is not None:
        print(f"\n[ÉXITO] Registro '{direccion}' localizado correctamente:")
        print("-" * 45)
        for clave, valor in registro_encontrado.items():
            print(f"  • {clave:<12}: {valor}")
        print("-" * 45)
        break
    else:
        print(f"[ERROR] La dirección '{direccion}' no existe en el mapa de memoria.")
        intentos += 1

if intentos == MAX_INTENTOS:
    print("\n[ALERTA DE SEGURIDAD] Límite máximo de consultas fallidas alcanzado.")
    print("Ciclo finalizado para prevenir desbordamiento de memoria en terminal.")