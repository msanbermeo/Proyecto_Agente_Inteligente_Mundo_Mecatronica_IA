<!--
Archivo generado/actualizado por un asistente AI.
Propósito: guiar a agentes de codificación (Copilot/AI) para ser productivos rápidamente en este repositorio.
-->

# Instrucciones rápidas para agentes AI

Estado actual (detectado automáticamente): este repositorio no contiene files de proyecto comunes en el árbol explorado; solo se detectó un archivo llamado `c` en la raíz. Muchas secciones abajo contienen pasos de detección y patrones a seguir cuando aparezcan artefactos típicos (package.json, pyproject.toml, etc.).

1) Objetivo principal
- Detectar el tipo de proyecto (Node/Python/.NET/Java) y ejecutar la secuencia de detección -> instalación -> pruebas -> lint.

2) Comandos de detección (PowerShell, Windows)
```powershell
Get-ChildItem -Path . -Recurse -Force -File
Get-ChildItem -Path . -Filter package.json -Recurse -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Filter pyproject.toml -Recurse -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Filter requirements.txt -Recurse -ErrorAction SilentlyContinue
Get-ChildItem -Path . -Filter README.md -Recurse -ErrorAction SilentlyContinue
```

3) Acciones según detección
- Node (si aparece `package.json`):
  - Instalar: `npm ci` o `npm install` si no hay lockfile.
  - Build: `npm run build` (si existe script `build`).
  - Tests: `npm test` o `npm run test`.
- Python (si aparece `pyproject.toml`, `requirements.txt` o `setup.py`):
  - Crear entorno: `python -m venv .venv` y activar `.\.venv\Scripts\Activate.ps1`.
  - Instalar: `pip install -r requirements.txt` o `pip install .` según corresponda.
  - Tests: `pytest -q` si hay un directorio `tests/` o archivos `test_*.py`.

4) Patrones y convenciones buscadas en este repo
- Estructura recomendada (si vas a agregar código):
  - Código fuente: `src/` o `lib/`.
  - Tests: `tests/` o `__tests__/` con nombres `test_*.py` o `*.spec.js`.
  - Entradas de scripts en `package.json` para Node.
- Nombres importantes detectables: en este momento no hay módulos ni paquetes detectables; abre el archivo `c` para determinar su contenido y lenguaje.

5) Integraciones y puntos externos
- No se detectaron integraciones externas (APIs, infra, bases de datos, CI config) en el árbol actual.
- Si aparece un `Dockerfile`, `.github/workflows/` o `azure-pipelines.yml` actualiza esta guía con los pasos de CI/CD específicos.

6) Cómo proponer cambios o ejecutar el repositorio localmente
- Si añades dependencias o scripts, actualiza este archivo con la sección "Comandos de build/test".
- Mantén las instrucciones cortas y reproducibles en PowerShell para desarrolladores Windows.

7) Ejemplos concretos del repositorio
- Archivo descubierto: `c` (raíz). Primera acción del agente: abrir `c` y determinar el lenguaje/propósito. Si el archivo es texto vacío o basura, reporta "archivo no interpretable" y busca otros archivos.

-- Hallazgos automáticos:

- El archivo `c` contiene una sola línea: ``pip install -r requirements.txt``. Esto sugiere que el repositorio puede ser (o pretender ser) un proyecto Python que documenta el comando para instalar dependencias.

- Recomendación para el agente: si tras abrir `c` se detecta un proyecto Python (ej.: `requirements.txt`, `pyproject.toml`, `.py`), ejecutar el flujo de Python descrito más arriba. Si no hay `requirements.txt`, reportar que el comando no es reproducible.

8) Reglas para agentes AI (operacionales)
- No modificar archivos fuera de una rama de trabajo; crear PRs pequeñas.
- Antes de cambios de alto impacto (p. ej. actualización de dependencias principales), ejecutar pruebas locales y documentar el resultado en el PR.

9) Actualización de esta guía
- Si encuentras `package.json`, `pyproject.toml`, `Makefile`, `Dockerfile` o `.github/workflows/`, añade una sección breve con los comandos exactos que usaste para construir/probar.

Si alguna sección está incompleta o detectas artefactos que debería conocer, actualiza este archivo y pide revisión humana.
