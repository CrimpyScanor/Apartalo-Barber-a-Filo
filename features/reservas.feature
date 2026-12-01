
# language: es

Característica: Validación de disponibilidad de reservas
  Como cliente de Barbería Filo
  Quiero reservar una cita respetando la disponibilidad
  Para evitar conflictos de horarios y reservas duplicadas

  Escenario: Reservar una cita disponible
    Dado que no existen citas para ese horario
    Cuando el cliente solicita una cita para el 30/11/2026 a las 10:00
    Entonces la reserva debe ser aceptada

  Escenario: Rechazar dos citas del mismo cliente en un día
    Dado que el cliente ya tiene una cita el 30/11/2026
    Cuando intenta reservar otra cita ese mismo día
    Entonces la reserva debe ser rechazada

  Escenario: Permitir tres citas en el mismo horario
    Dado que existen dos citas para el 30/11/2026 a las 10:00
    Cuando otro cliente solicita una cita en ese horario
    Entonces la reserva debe ser aceptada

  Escenario: Rechazar una cuarta cita en el mismo horario
    Dado que existen tres citas para el 30/11/2026 a las 10:00
    Cuando otro cliente solicita una cita en ese horario
    Entonces la reserva debe ser rechazada

  Escenario: Permitir reservar en otro día
    Dado que el cliente tiene una cita el 30/11/2026
    Cuando solicita otra cita para el 01/12/2026
    Entonces la reserva debe ser aceptada
