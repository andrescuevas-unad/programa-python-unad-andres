# Problema 1:
# Una matriz almacena datos correspondientes a sesiones de clientes en
# una plataforma digital, con el siguiente formato por fila:
# [ID del Cliente, Duración de la sesión (en segundos), Número de clics]
# Se requiere desarrollar una herramienta que permita evaluar el nivel de
# compromiso de cada sesión.


# 1. Datos iniciales: Matriz con al menos 5 sesiones
# Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    ["CLI-101", 240, 12],  # Cumple Alto (> 180 y > 8)
    ["CLI-102", 45, 5],    # Cumple Bajo (< 60)
    ["CLI-103", 150, 6],   # Cumple Medio (no cumple ni Alto ni Bajo)
    ["CLI-104", 200, 2],   # Cumple Bajo (clics < 3)
    ["CLI-105", 180, 8],   # Cumple Medio (valores límite exactos, no mayores)
    ["CLI-106", 310, 15]   # Cumple Alto (> 180 y > 8)
]

# 2. Módulos: Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):
    """
    Evalúa la duración y el número de clics de una sesión
    y retorna el nivel de compromiso ('Alto', 'Bajo' o 'Medio').
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# 3. Salida: Informe que lista el ID del cliente y su clasificación final
def generar_informe(matriz_sesiones):
    print("========================================")
    print("   INFORME DE COMPROMISO DE CLIENTES    ")
    print("========================================")
    print(f"{'ID Cliente':<15} | {'Nivel de Compromiso'}")
    print("-" * 40)
    
    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} | {nivel}")
        
    print("========================================")
    
# Ejecución del programa
if __name__ == "__main__":
    generar_informe(sesiones)