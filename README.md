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

## Reflexión

**1. ¿Qué aporta ejecutar las pruebas en GitHub Actions en lugar de solo localmente?**

Aporta automatización: cada vez que se sube un cambio o se abre un Pull
Request, GitHub ejecuta las pruebas y registra si pasaron o fallaron, así no
depende de que yo me acuerde de lanzarlas. Además las ejecuta en un entorno
limpio (Ubuntu con Python 3.12), distinto de mi equipo (Kali con Python 3.14),
lo que hace más fiable el resultado. En local existe el riesgo de olvidar
ejecutar las pruebas y subir código roto.

**2. ¿Qué sucede cuando un Pull Request contiene un fallo?**

Cuando un Pull Request contiene un fallo, GitHub Actions lo detecta
automáticamente, marca el check en rojo y muestra en el log qué pruebas
fallaron. En mi PR #2, al cambiar el umbral a 0.1 m, fallaron
`test_unsafe_distance` y `test_boundary_distance`, porque el robot devolvía
`True` con 0.2 m y 0.5 m en vez de detenerse. Al restaurar el umbral a 0.5 m y
subir la corrección a la misma rama, el check se ejecutó de nuevo y pasó a
verde. El rojo sirve de aviso, pero por sí solo no impide hacer el merge: para
eso haría falta proteger `main`.

**3. ¿Para qué sirve proteger la rama `main`?**

Proteger la rama `main` sirve para garantizar que el código principal sea
siempre estable y funcional, evitando errores o cambios accidentales
directamente en ella. Se configura exigiendo que todo cambio llegue mediante un
Pull Request y que el check `test` esté en verde antes de poder fusionarlo. En
mi PR #2 el check estaba en rojo y el botón de merge seguía disponible; con la
protección activada, ese merge quedaría bloqueado hasta corregir el fallo.

**4. ¿En qué se diferencian CI, Continuous Delivery y Continuous Deployment?**

La diferencia principal está en el nivel de automatización, desde que se
escribe el código hasta que llega al usuario final:

- **CI (Integración Continua):** automatiza la construcción y las pruebas cada
  vez que se integran cambios. En mi práctica es `ci.yml`, que ejecuta `pytest`
  en cada push o Pull Request.
- **Continuous Delivery (Entrega Continua):** automatiza el empaquetado para
  que el software esté listo para publicarse en cualquier momento, pero
  requiere aprobación humana para lanzarlo. En mi práctica es `release.yml`,
  que al subir la etiqueta `v1.0.0` repite las pruebas y genera el artefacto
  `robot-demo`.
- **Continuous Deployment (Despliegue Continuo):** va un paso más allá y
  publica automáticamente en producción cada cambio que supera las pruebas, sin
  intervención humana. En mi práctica no se aplica: el artefacto se descarga y
  se comprueba a mano, y no se despliega en ningún robot.

**5. ¿Es suficiente superar cuatro pruebas para desplegar software en un robot físico?**

No, no es suficiente. Aunque las pruebas unitarias confirman que la lógica
básica del código funciona, no garantizan por sí solas que el software sea
seguro para operar en un robot físico real. Mis cuatro pruebas solo comprueban
una función (`can_move`) con unos pocos valores. No cubren el sensor real
(ruido, fallos o datos que no son números), los tiempos de reacción, ni cómo
responden los motores en condiciones reales. Antes de desplegar en un robot
físico harían falta, además, simulación, pruebas de integración, aprobación
humana y un plan para volver atrás si algo falla.

## Ampliación DevSecOps

**¿Debe una vulnerabilidad detectada bloquear la entrega?**

Sí, por defecto debe bloquearla, aunque conviene establecer excepciones
controladas para evitar la parálisis del desarrollo. En mi pipeline, `pip-audit`
hace fallar el check `test` y, como `main` está protegida, se bloquea el merge.
Tiene sentido por tres motivos: detiene los fallos conocidos antes de
integrarlos (prevención temprana), corregir antes del merge es más rápido y
barato que mitigar una brecha en un entorno activo, y obliga al equipo a tratar
la seguridad como un requisito de calidad al mismo nivel que las pruebas.

El riesgo es el falso positivo: una vulnerabilidad no explotable, por ejemplo un
fallo en una función de una librería que mi código nunca llama. Si el bloqueo es
rígido, genera fatiga de alertas, retrasa la entrega sin motivo real y lleva a
saltarse los controles. Por eso haría falta poder registrar excepciones
justificadas para una vulnerabilidad concreta (`pip-audit` permite ignorar un
identificador con `--ignore-vuln`), algo que mi pipeline no tiene configurado.

**¿Incorporaría CodeQL?**

CodeQL analiza el código fuente en busca de fallos de seguridad, mientras que
`pip-audit` revisa las librerías, así que se complementan. En mi proyecto, de
unas 15 líneas, no lo incorporaría: se revisa a mano en segundos y añadiría
tiempo de ejecución y complejidad innecesarios. En un proyecto grande, con
miles de líneas y varios desarrolladores, sí lo recomendaría: rastrear a mano
cómo viajan los datos desde la entrada del usuario hasta funciones críticas es
inviable, y CodeQL automatiza esa auditoría en cada Pull Request.
