
import pytest
from apartalo.reglas import validar_reserva


def test_aceptar_reserva_disponible():
    citas = []
    assert validar_reserva(
        citas, "cliente1", "2026-11-30", "10:00"
    ) is True


def test_rechazar_reserva_duplicada():
    citas = [
        {"cliente": "cliente1", "fecha": "2026-11-30", "hora": "10:00"}
    ]

    with pytest.raises(ValueError):
        validar_reserva(
            citas, "cliente1", "2026-11-30", "12:00"
        )


def test_aceptar_tercera_cita():
    citas = [
        {"cliente": "cliente1", "fecha": "2026-11-30", "hora": "10:00"},
        {"cliente": "cliente2", "fecha": "2026-11-30", "hora": "10:00"}
    ]

    assert validar_reserva(
        citas, "cliente3", "2026-11-30", "10:00"
    ) is True


def test_rechazar_cuarta_cita():
    citas = [
        {"cliente": "cliente1", "fecha": "2026-11-30", "hora": "10:00"},
        {"cliente": "cliente2", "fecha": "2026-11-30", "hora": "10:00"},
        {"cliente": "cliente3", "fecha": "2026-11-30", "hora": "10:00"}
    ]

    with pytest.raises(ValueError):
        validar_reserva(
            citas, "cliente4", "2026-11-30", "10:00"
        )


def test_aceptar_mismo_cliente_otro_dia():
    citas = [
        {"cliente": "cliente1", "fecha": "2026-11-30", "hora": "10:00"}
    ]

    assert validar_reserva(
        citas, "cliente1", "2026-12-01", "10:00"
    ) is True
