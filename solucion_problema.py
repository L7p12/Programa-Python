
# Matriz con los datos de las sesiones
# [ID del Cliente, Duración en segundos, Número de clics]

sesiones = [
    [101, 250, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 50, 10],
    [106, 300, 15]
]

# Función para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Mostrar el informe de resultados
print("===================================")
print(" INFORME DE COMPROMISO DE CLIENTES")
print("===================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print(f"Cliente: {id_cliente} | Compromiso: {clasificacion}")
