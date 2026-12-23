# K-SUSTAIN

**Temporal Sustainability of Agricultural Management Zones**  
**Explorador temporal de clases de manejo**

K-SUSTAIN Open es una demostración de software científico bilingüe e independiente para explorar cómo pueden mostrarse diferencias ilustrativas entre clases agrícolas adyacentes a través de eventos de cosecha. La versión inicial usa registros sintéticos inventados únicamente con fines educativos y de demostración de la interfaz.

> **Solo datos sintéticos.** Los registros `SYN-A`, `SYN-B` y `SYN-C` se inventaron de forma independiente y no corresponden a lotes reales. No son evidencia empírica, resultados científicos ni recomendaciones de manejo.

## Manuales de usuario

- [Manual de usuario en español (PDF)](docs/USER_MANUAL_ES.pdf)
- [English user manual (PDF)](docs/USER_MANUAL_EN.pdf)
- [Fuente del manual en español](docs/USER_MANUAL_ES.md)
- [English manual source](docs/USER_MANUAL_EN.md)

## Funciones de la versión 0.1.0

- Interfaz oscura bilingüe en Streamlit, con rótulos en inglés y español.
- Resumen de los registros sintéticos demostrativos.
- Explorador de población para eventos de cosecha inventados.
- Dinámica de contrastes con barras agrupadas por par adyacente, referencia cero y ejemplos positivos, nulos y negativos.
- Botón para descargar el CSV sintético completo.
- Ejemplo prospectivo para seleccionar un evento sintético posterior.
- Mis datos para validar de forma básica el esquema CSV y mostrar una vista previa en la sesión.
- Reproducibilidad con el protocolo demostrativo y sus límites.

La aplicación no estima incertidumbre estadística, no realiza inferencia científica validada, no ajusta un modelo histórico ni emite recomendaciones agronómicas. Mis datos comprueba el esquema y muestra una vista previa; no es un motor general de procesamiento científico.

## Controles de desarrollo

```bash
python -m pip install -r requirements-dev.txt
pytest
cffconvert --validate --infile CITATION.cff
```

## Ejecución local

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Elige el idioma en el selector superior. El CSV sintético está en [`data/synthetic_demo.csv`](data/synthetic_demo.csv).

## Privacidad

Los registros incluidos son sintéticos y no contienen coordenadas, mapas, datos comerciales de rendimiento ni hallazgos de estudios empíricos. En uso local, los CSV se leen en memoria durante la sesión actual y esta aplicación no los transmite ni escribe en disco. En un despliegue remoto, el archivo se envía al servidor donde se ejecuta Streamlit; el código de la aplicación no lo escribe en disco, pero el alojamiento, la red o el despliegue pueden aplicar sus propios controles de registro, acceso y retención. Revisa esos controles antes de cargar datos confidenciales.

## Cita y licencia

Consulta [`CITATION.cff`](CITATION.cff) para los metadatos de cita y [`LICENSE`](LICENSE) para los términos de licencia.
