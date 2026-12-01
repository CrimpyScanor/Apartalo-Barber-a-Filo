"""Reglas de negocio de mi variante (Ejercicio 6).

Aquí van las funciones de R1 y R2. Escríbelas con TDD:
primero una prueba que falle (ROJO), luego el código mínimo para que pase (VERDE),
y después mejora el código sin romper las pruebas (REFACTOR).

Si una entrada no tiene sentido (horas negativas, un servicio que no existe, etc.),
la función debe lanzar ValueError.
"""
"""Reglas de negocio de Apartalo."""


"""Reglas de negocio de Apartalo."""


def validar_reserva(citas, cliente, fecha, hora):
    """
    R3 - Validación de disponibilidad de citas.

    - Un cliente solo puede tener una cita por día.
    - Se permiten máximo tres citas en el mismo horario.
    """

    for cita in citas:
        if cita["cliente"] == cliente and cita["fecha"] == fecha:
            raise ValueError(
                "El cliente ya tiene una cita reservada ese día."
            )

    citas_mismo_horario = sum(
        1
        for cita in citas
        if cita["fecha"] == fecha and cita["hora"] == hora
    )

    if citas_mismo_horario >= 3:
        raise ValueError(
            "No hay disponibilidad para ese horario."
        )

    return True