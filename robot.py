# robot.py
# Módulo que decide si un robot móvil puede avanzar según la distancia
# medida por un sensor (en metros).


def can_move(distance: float) -> bool:
    """Return True if the robot can move safely."""
    # Una distancia negativa no es física: es un error del sensor o del
    # programa que llama a la función, así que lanzamos una excepción.
    if distance < 0:
        raise ValueError("Distance cannot be negative")

    # Solo puede avanzar si la distancia es ESTRICTAMENTE mayor que 0.5 m.
    # Con exactamente 0.5 m la comparación da False, es decir, se detiene.
    return distance > 0.5
