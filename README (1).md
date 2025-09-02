# Proyecto: Control de Consumo Eléctrico

## Integrantes

-   ALONDRA AMINTA ANDRADE ESCOBAR --- SMSS069624
-   JAIRO ANTONIO VASQUEZ MARTINEZ --- SMSS026624

## Informe sobre la Implementación del Código

### 1) Ventajas frente a un solo archivo sin modularizar

Aunque el programa se mantiene en un único archivo `.py`, está
organizado en secciones bien definidas: Modelos, Lógica, Utilidades de
Entrada/Salida y Presentación.\
Esta estructura modular aporta ventajas claras: - **Mantenibilidad y
claridad**: cada bloque tiene su responsabilidad, lo que facilita
cambios futuros.\
- **Reutilización y pruebas**: las funciones y clases pueden probarse de
forma aislada.\
- **Menos errores por acoplamiento**: cambios en la entrada o la salida
no afectan los cálculos internos.\
- **Escalabilidad**: la estructura ya permite dividir en varios módulos
físicos sin dificultad.\
- **Claridad de dominio**: las clases representan conceptos reales del
problema, evitando confusiones.

### 2) Programación Orientada a Objetos (POO)

Se aplicó la POO a través de diferentes clases con papeles
específicos: - **Appliance**: representa un aparato eléctrico con sus
atributos y el método `kwh_mensual()`.\
- **Tarifa**: modela el precio del kWh y la moneda.\
- **LineaReporte**: contiene el consumo y costo calculado para un
aparato.\
- **Resumen**: concentra el total de kWh y costo del mes.\
- **CalculadoraConsumo**: servicio que orquesta el cálculo de todas las
líneas y genera el resumen.

Este diseño sigue principios de responsabilidad única, encapsulamiento y
bajo acoplamiento.

### 3) GitHub y el trabajo colaborativo

El uso de GitHub facilitó la colaboración en equipo de la siguiente
manera: - **Issues**: cada mejora o problema se registró como *issue*
(ejemplo: ordenar el reporte por consumo).\
- **Ramas**: cada integrante trabajó en su propia *branch* (ejemplo:
`feature/orden-reporte`, `fix/validaciones-io`).\
- **Pull Requests**: se integraron cambios mediante revisión de código
entre compañeros.\
- **Commits claros**: se documentó cada cambio (ejemplo:
`feat(report): ordenar por kWh y agregar totales`).\
- **Menos conflictos**: la separación del código por capas permitió que
cada miembro modificara áreas distintas.

**Ejemplo concreto**: mientras una persona implementaba la validación de
días en Utilidades I/O, otra ordenaba los resultados en
CalculadoraConsumo, y ambas modificaciones se integraron sin conflictos
gracias a la organización.
