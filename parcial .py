from dataclasses import dataclass
from typing import List, Tuple

    
# ======== MODELOS ========
@dataclass
class Appliance:
    nombre: str
    potencia_w: float
    horas_dia: float
    dias_mes: int
    cantidad: int = 1

    def kwh_mensual(self) -> float:
        return (self.potencia_w * self.horas_dia * self.dias_mes * self.cantidad) / 1000.0


@dataclass
class Tarifa:
    precio_kwh: float
    moneda: str = "USD"


@dataclass
class LineaReporte:
    aparato: Appliance
    kwh: float
    costo: float


@dataclass
class Resumen:
    total_kwh: float
    total_costo: float


# ======== LÓGICA ========
class CalculadoraConsumo:
    def __init__(self, tarifa: Tarifa):
        self.tarifa = tarifa

    def calcular_linea(self, aparato: Appliance) -> LineaReporte:
        kwh = aparato.kwh_mensual()
        costo = kwh * self.tarifa.precio_kwh
        return LineaReporte(aparato=aparato, kwh=kwh, costo=costo)

    def calcular_todo(self, aparatos: List[Appliance]) -> Tuple[List[LineaReporte], Resumen]:
        lineas = [self.calcular_linea(a) for a in aparatos]
        lineas.sort(key=lambda x: x.kwh, reverse=True)
        total_kwh = sum(l.kwh for l in lineas)
        total_costo = sum(l.costo for l in lineas)
        return lineas, Resumen(total_kwh=total_kwh, total_costo=total_costo)


# ======== UTILIDADES I/O ========
def leer_float(prompt: str, minimo: float = 0.0) -> float:
    while True:
        try:
            v = float(input(prompt).strip())
            if v < minimo:
                print(f"Debe ser >= {minimo}. Intenta de nuevo.")
                continue
            return v
        except ValueError:
            print("Entrada inválida, intenta de nuevo (usa números).")


def leer_int(prompt: str, minimo: int = 0) -> int:
    while True:
        try:
            v = int(input(prompt).strip())
            if v < minimo:
                print(f"Debe ser >= {minimo}. Intenta de nuevo.")
                continue
            return v
        except ValueError:
            print("Entrada inválida, intenta de nuevo (usa enteros).")


def capturar_aparatos() -> List[Appliance]:
    print("\nIngresa los aparatos eléctricos. Deja el nombre vacío para terminar.\n")
    aparatos: List[Appliance] = []
    while True:
        nombre = input("Nombre del aparato (o Enter para finalizar): ").strip()
        if not nombre:
            break
        potencia = leer_float("Potencia en Watts (ej. 150): ", minimo=1.0)
        horas = leer_float("Horas de uso por día (ej. 3.5): ", minimo=0.0)
        dias = leer_int("Días de uso al mes (1-31): ", minimo=1)
        cantidad = leer_int("Cantidad de aparatos iguales: ", minimo=1)
        aparatos.append(Appliance(nombre=nombre, potencia_w=potencia, horas_dia=horas, dias_mes=dias, cantidad=cantidad))
        print("Aparato agregado.\n")
    if not aparatos:
        print("No se ingresaron aparatos.\n")
    return aparatos


# ======== FORMATO DE SALIDA ========
def imprimir_reporte(lineas: List[LineaReporte], resumen: Resumen, moneda: str) -> None:
    print("\n=== REPORTE DE CONSUMO MENSUAL ===\n")
    headers = ["#", "Aparato (cant)", "Potencia W", "Horas/día", "Días/mes", "kWh/mes", f"Costo ({moneda})"]
    widths = [4, 26, 12, 12, 10, 12, 16]

    def row(cols):
        return " ".join(str(c).ljust(w) for c, w in zip(cols, widths))

    print(row(headers))
    print("-" * sum(widths))

    for i, linea in enumerate(lineas, start=1):
        a = linea.aparato
        cols = [
            i,
            f"{a.nombre} ({a.cantidad})",
            f"{a.potencia_w:.0f}",
            f"{a.horas_dia:.2f}",
            a.dias_mes,
            f"{linea.kwh:.2f}",
            f"{linea.costo:.2f}",
        ]
        print(row(cols))

    print("-" * sum(widths))
    print(row([" ", " ", " ", " ", "TOTAL:", f"{resumen.total_kwh:.2f}", f"{resumen.total_costo:.2f}"]))
    print("\nConsejo: prioriza reducir uso en los aparatos con mayor kWh/mes para optimizar el gasto.\n")


# ======== MAIN ========
def main():
    print("\n=== Control de Consumo Eléctrico — El Salvador ===\n")
    print("Este programa te ayuda a registrar aparatos y calcular su consumo mensual.")
    print("Los datos se piden por consola y el resultado se muestra como tabla.\n")

    precio = leer_float("Precio por kWh (ej. 0.20 para 0.20 USD/kWh): ", minimo=0.0)
    tarifa = Tarifa(precio_kwh=precio, moneda="USD")

    aparatos = capturar_aparatos()
    calc = CalculadoraConsumo(tarifa)
    lineas, resumen = calc.calcular_todo(aparatos)
    imprimir_reporte(lineas, resumen, tarifa.moneda)


if __name__ == "__main__":
    main()