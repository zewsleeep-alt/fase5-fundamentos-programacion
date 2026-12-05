def clasificar(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


sesiones = [
    ["C1", 240, 12],
    ["C2", 45, 5],
    ["C3", 120, 2],
    ["C4", 150, 6],
    ["C5", 300, 10],
]

for fila in sesiones:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]
    nivel = clasificar(duracion, clics)
    print(f"Cliente: {id_cliente} -> Compromiso: {nivel}")