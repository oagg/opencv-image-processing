# Comprobaciones

La ejecución local se revisó el 19 de diciembre de 2026 con Python 3.10.11, OpenCV 4.10.0, NumPy 2.2.6 y Matplotlib 3.10.7 en macOS.

| Comprobación | Resultado |
| --- | --- |
| Ejecución de las 58 celdas con `scripts/run_pipeline.py` | Completada; 32 figuras y `metricas.json` |
| Pruebas con entradas sintéticas | 6 aprobadas |
| Formato del notebook y compilación de sus celdas | Correctos |
| Fotos distribuidas | Sin EXIF y con los mismos píxeles de trabajo del IP1 |
| Calibración con las muestras ya disponibles del proyecto original | 13 tableros detectados; RMS de ajuste de 0,4087 px |

También se revisaron visualmente la grilla de distorsión y la localización de las dos componentes rojas.

La calibración se comprobó leyendo las muestras existentes, que no se incluyen en esta carpeta. Quedan por probar la descarga desde cero, la instalación en un entorno nuevo y la interfaz de JupyterLab.

## Cambios técnicos respecto al IP1

- Semilla fija para repetir las pruebas con ruido.
- Síntesis radial con `undistortPointsIter` y corrección con los mismos coeficientes.
- Suavizado gaussiano explícito antes de Canny.
- RMS de reproyección para resumir el ajuste de calibración.
- Corrección de las descripciones de unsharp masking y de la representación oponente lineal.
