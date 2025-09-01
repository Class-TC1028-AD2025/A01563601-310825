
def calcular_impuesto(costo: float) -> float:

    if costo > 50:
        return costo * 0.15
    else:
        return costo * 0.10


def calcular_propina(costo: float) -> float:

    if costo > 50:
        return costo * 0.20
    else:
        return costo * 0.15


def main():

    try:
        costo = float(input("Costo de la comida: "))
        if costo < 0:
            raise ValueError("El costo no puede ser negativo.")
    except ValueError as e:
        print(f"Entrada inválida: {e}")


    impuesto = calcular_impuesto(costo)
    propina = calcular_propina(costo)
    total = costo + impuesto + propina


    print(f"Impuesto: {impuesto:.2f}\nPropina: {propina:.2f}\nTotal: {total:.2f}")


if __name__ == "__main__":
    main()
