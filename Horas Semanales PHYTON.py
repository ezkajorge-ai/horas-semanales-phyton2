matriz_horas = [
    ["Ana", 8, 7, 8, 8, 7],
    ["Luis", 8, 8, 8, 8, 8],
    ["Camila", 9, 9, 8, 9, 9],
    ["Diego", 8, 8, 9, 8, 8],
]


def calcular_jornada(horas_diarias):
    """Devuelve el total semanal y la clasificación de una persona."""
    total = sum(horas_diarias)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total, clasificacion


if __name__ == "__main__":
    print("Recurso | Horas semanales | Jornada")

    for nombre, *horas_diarias in matriz_horas:
        total, clasificacion = calcular_jornada(horas_diarias)
        print(f"{nombre} | {total} h | {clasificacion}")