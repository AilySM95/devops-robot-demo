# Declaración de uso de Inteligencia Artificial

Práctica: ciclo básico DevOps con GitHub Actions 

## 1. Herramientas y modelos

- **Claude** (Anthropic), asistente de IA generativa, usado desde su aplicación
  de chat. Modelo: Claude Sonnet 5.5.
- Otras herramientas de IA generativa: ninguna.

## 2. Finalidad

Usé la IA como apoyo para hacer la práctica paso a paso:

- **Guía y explicación:** me indicó el orden de las fases y me explicó para qué
  sirve cada comando y cada paso (Git, ramas, Pull Requests, etiquetas, GitHub
  Actions), resolviendo las dudas que me iban surgiendo.
- **Código y archivos de partida:** `robot.py`, `test_robot.py`,
  `requirements.txt`, `.gitignore`, el README inicial y los workflows `ci.yml`
  y `release.yml`.
- **Depuración:** un `IndentationError` al pegar `robot.py` en la terminal; el
  rechazo del `git push` por privacidad del correo (error GH007), resuelto con
  el correo noreply de GitHub; y la lectura de los logs de las ejecuciones de
  Actions, tanto la fallida como las correctas.
- **Avisos a Discord:** cómo conectar el repositorio con un webhook.
- **Documentación:** revisión y ajuste de las respuestas de reflexión del
  README, y redacción de este archivo.

## 3. Prompts relevantes

- "Actúa como mentor técnico de DevOps. Necesito completar la práctica Ciclo básico DevOps con GitHub Actions", cuyo enunciado adjunto en PDF, guiandome paso a paso y explicandome para que sirve cada comando, tras su ejecucion indicame el resultado esperado, y comprueba los comandos y el codigo antes de entregarmelos, de preferencia comenta el codigo para que me quede claro, ayudame a diagnosticar cualquier error, no modifiques las pruebas para ocultar el fallo provocado y no me pidas ni guardes tokens ni contraseñas."


## 4. Contribuciones

| Parte del trabajo | Origen |
|---|---|
| `robot.py`, `test_robot.py`, `requirements.txt`, `.gitignore` | Generados con IA; yo los copié, ejecuté y comprobé |
| `ci.yml` y `release.yml` | Generados con IA; yo los pegué, revisé y ejecuté |
| README: propósito del módulo y ejecución de pruebas | Generado con IA |
| README: sección de reflexión | Escribí un borrador de cada respuesta; la IA me indicó qué faltaba y propuso una version, que revisé y ajustepara la version final. |
| Fallo provocado (0.1) y corrección (0.5) | Indicados por la práctica; comandos propuestos por la IA y ejecutados por mí |
| Issue, ramas, commits, Pull Request, merge y etiqueta `v1.0.0` | Realizados por mí siguiendo la guía de la IA |
| `AI_USAGE.md` | Redactado por la IA; revisado por mí |

## 5. Validación humana

- Ejecuté cada comando en mi propia terminal y comprobé que la salida
  coincidía con el resultado esperado.
- Ejecuté las pruebas en local (`4 passed`) y comprobé que también pasaban en
  GitHub Actions.
- Provoqué el fallo a propósito, leí el log (2 pruebas fallidas) y entendí por
  qué fallaban: con 0.1 el robot avanzaba con 0.2 m y 0.5 m.
- Comprobé que, tras restaurar `0.5`, el Pull Request pasaba a verde antes de
  fusionarlo.
- Descargué el artefacto `robot-demo`, lo descomprimí y comparé su `robot.py`
  con el de mi repositorio con `diff`.
- Comprobé que los avisos del repositorio llegan al canal de Discord.
- Redacte y ajuste de acuerdo a las recomendaciones de la IA una a una las respuestas de reflexión.
