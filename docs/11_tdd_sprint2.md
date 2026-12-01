# 11. TDD del Sprint 2
> Evidencia 2 · Ejercicio 3 · Temas 8 y 9 · 🎩 desarrollador

## 11.1 Una regresión de verdad

**Commit ROJO** (pruebas con la regla nueva):
**Commit VERDE** (código corregido):

Salida de pytest en ROJO:

```text
(pega aquí la salida)
```

- **¿Cuántas pruebas fallaron y cuáles?**
- **¿Acerté en mi predicción de la tabla FIT?**
- **¿El defecto estaba en la prueba o en el código?**
- **¿Qué pasaría si "arreglara" la prueba sin hablar con el PO?**

## 11.2 R3 con TDD

Función: `reglas.<nombre>()`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

Decisiones de PO sobre dudas de R3:
## 11.2 R3 con TDD

**Función:** `reglas.validar_reserva()`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
|---|---|---|---|
| 1 | `2dba420` | `a40cf98` | No realizado |

**Descripción del ciclo TDD:**

- **ROJO:** Se ejecutaron cinco pruebas. Tres pasaron y dos fallaron porque la función todavía no rechazaba las reservas duplicadas del mismo cliente ni las reservas que excedían la capacidad del horario.
- **GREEN:** Se implementaron las validaciones correspondientes en `validar_reserva()`. Las cinco pruebas pasaron correctamente.
- **REFACTOR:** No se realizó una fase independiente de refactorización.

**Decisiones de PO sobre dudas de R3:**

La regla implementada contempla un máximo de una cita por cliente al día y un máximo de tres citas por horario. Estos criterios fueron reconstruidos a partir del contexto previo del proyecto y deben contrastarse con el requisito original o confirmarse con el Product Owner antes de cerrar la entrega.

## 11.3 R3 de escenario a prueba

- `.feature`: `features/<archivo>.feature`
- Prueba de aceptación: `tests/aceptacion/<archivo>.py`
## 11.3 R3 de escenario a prueba

- **Archivo Gherkin:** `features/reservas.feature`
- **Pruebas de aceptación:** `tests/aceptacion/test_r3_reservas.py`

Se implementaron cinco escenarios de aceptación para comprobar
el comportamiento de la regla R3.

**Resultado de ejecución:**

```text
5 passed in 0.01s

## 11.4 Un requisito no funcional más

- **Restricción:** La validación de una reserva con 1,000 citas registradas debe completarse en menos de un segundo.
- **Por qué esta y no otra:** El rendimiento es importante para ofrecer una experiencia ágil al usuario, incluso cuando aumenta la cantidad de reservas almacenadas.
- **Prueba:** `tests/rnf/test_rnf_rendimiento.py`
- **Cómo quedó mi DoD:** La función `validar_reserva()` acepta una nueva reserva con 1,000 registros existentes y cumple el límite de tiempo establecido. La prueba automatizada fue aprobada.

## 11.5 Cobertura de R3

- **Caminos** (cada `return` y cada `raise`):
  - `raise ValueError`: cuando el cliente ya tiene una cita ese día.
  - `raise ValueError`: cuando el horario ya tiene tres citas.
  - `return True`: cuando la reserva cumple las reglas.
- **Caminos que recorren mis pruebas:** Los cinco casos unitarios comprueban los dos rechazos y las reservas permitidas.
- **Cobertura:** Se ejercitaron las tres salidas de la función (`return` y ambos `raise`) mediante las pruebas unitarias. No se calculó un porcentaje con una herramienta de cobertura.
- **Resultado final de `pytest`:** 23 passed in 0.03s.