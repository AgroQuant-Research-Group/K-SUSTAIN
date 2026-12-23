# K-SUSTAIN Open — Manual de usuario

**Temporal Sustainability of Agricultural Management Zones**  
Versión 0.1.0 · Edición en español

> **Solo datos demostrativos.** Todos los registros de este manual y del CSV incluido son sintéticos y educativos. `SYN-A`, `SYN-B` y `SYN-C` son ejemplos inventados, sin correspondencia con un lote real. Los valores mostrados no son observaciones ni resultados científicos.

## Cómo leer las capturas

Cada captura muestra la aplicación Open. El **marcador 1** señala el módulo que se abre en el menú izquierdo. El **marcador 2** encuadra la zona que hay que revisar o utilizar después de abrirlo. Parte del contenido puede quedar debajo del área visible; desplázate cuando se indique. El selector superior cambia entre inglés y español.

## 1. Overview — Resumen

![Pantalla Overview: el marcador 1 abre el módulo y el 2 encuadra el resumen sintético.](manual_assets/overview_es.png)

**Qué ves.** La página presenta la pregunta, identifica la aplicación como demostración sintética y distingue las posiciones de evento de cosecha de las combinaciones únicas lote–evento. Con los datos incluidos informa 3 posiciones temporales y 9 combinaciones lote–evento. También muestra la cantidad de lotes sintéticos, registros y clases ilustrativas.

**Prueba.** Abre Overview con el marcador 1. Lee el aviso de datos sintéticos y la nota; después compara las tres líneas de clase entre eventos. Los valores solo sirven para demostrar la interfaz: no estiman persistencia ni permiten inferencia estadística.

## 2. Population Explorer — Explorador de población

![Population Explorer: el marcador 1 abre el módulo y el 2 encuadra el selector, el gráfico y la tabla.](manual_assets/population_es.png)

**Qué ves.** El selector contiene códigos inventados, como `SYN-A`, `SYN-B` y `SYN-C`. El gráfico muestra valores ilustrativos por evento de cosecha y clase; la tabla contiene la campaña sintética, el cultivo, la superficie, la clase y el valor correspondiente. El botón **Descargar CSV sintético** guarda el ejemplo completo incluido.

**Prueba.** Abre Population Explorer, elige `SYN-A` y revisa sus tres eventos. Luego elige `SYN-B` y observa su ejemplo con dos clases. Usa la tabla para distinguir un evento de cosecha de la etiqueta de campaña. La aplicación no usa ubicaciones ni mapas.

## 3. Contrast Dynamics — Dinámica de contrastes

![Contrast Dynamics: el marcador 1 abre el módulo y el 2 encuadra el selector, el gráfico y la tabla sintéticos.](manual_assets/contrasts_es.png)

**Qué ves.** El gráfico agrupa barras separadas por par de clases adyacentes en cada posición temporal de cosecha. La escala vertical incluye una línea horizontal de referencia en cero. La tabla etiqueta cada diferencia sintética como positiva, nula o negativa. Estas etiquetas describen solamente el signo de una cantidad ilustrativa.

**Prueba.** Abre Contrast Dynamics; `SYN-C` aparece seleccionado para demostrar los tres signos. En el Evento 1, los pares 1→2 y 2→3 son +1 y +2. En el Evento 2 son 0 y +1. En el Evento 3 son −1 y +2. Las barras agrupadas mantienen los dos contrastes separados. Elige `SYN-A` para ver un ejemplo con todas las diferencias positivas. Estos signos sintéticos no representan estados de soporte estadístico, persistencia empírica, pérdida de soporte ni inversión.

## 4. Prospective Example — Ejemplo prospectivo

![Prospective Example: el marcador 1 abre el módulo y el 2 encuadra los controles del lote y del evento.](manual_assets/prospective_es.png)

**Qué ves.** El lote sintético y el evento de cosecha seleccionados determinan las filas mostradas. Es un ejemplo sencillo de consulta de un evento posterior para un lote elegido.

**Prueba.** Abre Prospective Example, selecciona `SYN-A` y elige el Evento 3. Compara los valores por clase con los eventos anteriores en Population Explorer. Esto no es una validación prospectiva calibrada: la aplicación no ajusta un modelo histórico ni estima riesgo fuera de muestra.

## 5. My Data — Mis datos

![My Data: el marcador 1 abre el módulo y el 2 encuadra el esquema CSV y la zona de carga y vista previa.](manual_assets/mydata_es.png)

**Qué ves.** La página informa las columnas CSV requeridas: `field_code`, `harvest_event`, `campaign`, `crop`, `area_ha`, `class_id` y `yield_value`. El cargador hace una comprobación básica del esquema y de superficies positivas; luego muestra una vista previa de las filas dentro de la sesión actual.

**Prueba.** Abre My Data y revisa el esquema antes de elegir un CSV. Como ejemplo seguro, descarga el CSV sintético incluido desde Population Explorer o usa la vista previa de la tabla. En uso local, la aplicación procesa el archivo en la sesión actual y no lo transmite ni guarda. En un despliegue remoto, el archivo se envía al servidor donde se ejecuta Streamlit; el código de la app no lo guarda, pero el alojamiento, la red o la configuración pueden tener sus propias políticas de registro, acceso o retención. No cargues datos confidenciales en un despliegue que no hayas revisado. Esta página no calcula resultados científicos.

## 6. Reproducibility — Reproducibilidad

![Reproducibility: el marcador 1 abre el módulo y el 2 encuadra el protocolo y las limitaciones.](manual_assets/repro_es.png)

**Qué ves.** La página resume la diferencia ilustrativa utilizada en la visualización y describe las limitaciones de esta versión Open inicial.

**Prueba.** Abre Reproducibility y lee el protocolo y las limitaciones. La aplicación solo usa registros inventados; no contiene mapas, coordenadas, datos empíricos, estimaciones de incertidumbre, procedimientos inferenciales validados ni recomendaciones agronómicas.

## Recorrido de ejemplo: SYN-C

`SYN-C` es un código demostrativo inventado que forma parte del CSV sintético incluido, con valores elegidos para mostrar diferencias positivas, nulas y negativas. Empieza en Population Explorer para revisar sus filas, abre Contrast Dynamics para ver cada par adyacente por separado respecto de la línea cero y termina en Prospective Example para mostrar el Evento 3. El recorrido demuestra la navegación y la visualización; no guarda relación con lotes, establecimientos, productores ni resultados de investigación reales.

## Alcance y privacidad

K-SUSTAIN Open 0.1.0 es una demostración bilingüe de interfaz. Los datos incluidos se inventaron de forma independiente para fines educativos y de demostración del software. No contiene registros agrícolas reales, información espacial, mapas de lotes ni hallazgos de estudios inéditos. My Data solo ofrece una comprobación básica del esquema CSV y una vista previa; no es un motor general de procesamiento científico. El uso local y el remoto tienen límites distintos de transferencia de datos, descritos arriba. El software no formula afirmaciones causales ni recomendaciones de manejo.

## Ayuda

Para la instalación y el alcance, consulta el [README en español](../README_ES.md). Para inglés, consulta el [README principal](../README.md). El CSV de origen está disponible en [`data/synthetic_demo.csv`](../data/synthetic_demo.csv).
