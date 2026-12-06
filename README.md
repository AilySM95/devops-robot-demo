# devops-robot-demo

Ciclo básico DevOps con GitHub Actions.

## Propósito del módulo

`robot.py` contiene la función `can_move(distance)`, que recibe la distancia
(en metros) medida por el sensor de un robot móvil y decide si puede avanzar:

- Si la distancia es **mayor que 0.5 m**, el robot puede avanzar (`True`).
- Si es **menor o igual que 0.5 m**, debe detenerse (`False`).
- Si la distancia es **negativa**, lanza un `ValueError`.

Nota: este ejemplo es didáctico. Las pruebas unitarias no validan por sí solas
la seguridad de un robot físico.

## Ejecutar las pruebas en local

    python -m pytest -v
