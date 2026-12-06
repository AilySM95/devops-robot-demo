# test_robot.py
# Pruebas unitarias de robot.py, escritas con pytest.
# Cada función que empieza por "test_" es una prueba independiente.

import pytest  # librería de pruebas; la usamos para comprobar excepciones

from robot import can_move  # la función que vamos a probar


def test_safe_distance():
    # 1.0 m es mayor que 0.5 m: el robot PUEDE avanzar.
    assert can_move(1.0) is True


def test_unsafe_distance():
    # 0.2 m es menor que 0.5 m: el robot debe DETENERSE.
    assert can_move(0.2) is False


def test_boundary_distance():
    # Valor límite: con exactamente 0.5 m el robot debe DETENERSE.
    assert can_move(0.5) is False


def test_invalid_distance():
    # Una distancia negativa debe lanzar ValueError.
    # Si NO lanza el error, la prueba falla.
    with pytest.raises(ValueError):
        can_move(-1.0)
