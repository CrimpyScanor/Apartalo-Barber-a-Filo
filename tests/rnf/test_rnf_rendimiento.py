
import time

import pytest
from apartalo.reglas import validar_reserva


@pytest.mark.rnf
def test_validar_reserva_con_mil_citas_en_menos_de_un_segundo():
    citas = [
        {
            "cliente": f"cliente_{i}",
            "fecha": f"fecha_{i}",
            "hora": "10:00"
        }
        for i in range(1000)
    ]

    inicio = time.perf_counter()

    resultado = validar_reserva(
        citas,
        "cliente_nuevo",
        "2026-11-30",
        "10:00"
    )

    duracion = time.perf_counter() - inicio

    assert resultado is True
    assert duracion < 1.0
