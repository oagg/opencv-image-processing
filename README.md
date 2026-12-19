# Procesamiento de imágenes con OpenCV

Este proyecto nació del IP1 de Visión por Computadora. Reúne pruebas sobre seis fotos propias para comparar filtros, explorar distorsiones de lente y separar objetos por color.

**Autor:** Omar Andrés Gordillo Garcia  
**Herramientas:** Python, OpenCV, NumPy y Matplotlib

![Las seis fotografías del proyecto](resultados/00_dataset_completo.png)

## Qué hay en el proyecto

El notebook va desde la separación de canales de color hasta la segmentación de objetos. Incluye filtros de ruido, realce de nitidez, distorsión radial, aberración cromática, bordes, histogramas y umbralización.

Algunas pruebas usan las fotos tal como fueron tomadas. En otras se añade ruido o distorsión de forma controlada: así se conserva una imagen de referencia con la que medir el error.

## Algunos resultados

### El tipo de ruido cambia qué filtro conviene usar

![Mediana y gaussiano frente a ruido sal y pimienta](resultados/02c_sal_pimienta.png)

Al añadir sal y pimienta a la foto del molinillo, la mediana dio un PSNR de **27,67 dB**, frente a **24,80 dB** del gaussiano. La imagen con ruido, antes de filtrar, tenía **15,67 dB**. Es una comparación para ese tipo de ruido y esos parámetros; la foto nocturna plantea un problema diferente.

### La distorsión se ve mejor en las líneas rectas

![Barrel y pincushion sobre una grilla](resultados/03b_grilla_distorsion.png)

La grilla permite ver el efecto de barrel y pincushion. En la fachada del Louvre, corregir el barrel sintético llevó el PSNR de **23,38 a 34,16 dB**. Se midió la misma región central, dejando fuera el 15 % de cada borde. Los parámetros de la distorsión eran conocidos; la prueba no calibra la cámara del teléfono.

### Separar colores permite localizar algunos objetos

![Dos componentes rojas detectadas en la foto de los objetos](resultados/06i_objetos_detectados.png)

Con una máscara HSV, apertura, cierre y un filtro por área se localizaron **dos componentes rojas**: la navaja y la figura. El método busca regiones de color, así que sus umbrales necesitan ajustarse si cambian la escena o la iluminación.

Otras dos comprobaciones del notebook:

- El cálculo manual de Otsu y OpenCV coincidieron en el umbral **132**.
- El realce de un desenfoque de movimiento sintético redujo el MSE de **416,42 a 397,78**. La mejora fue pequeña: unsharp masking realza contraste y no recupera todo el detalle perdido.

Los números completos están en [`resultados/metricas.json`](resultados/metricas.json). Se generaron con semilla **42**, OpenCV **4.10.0** y NumPy **2.2.6**.

## Cómo ejecutarlo

La ejecución se comprobó con **Python 3.10.11 en macOS**. Desde la carpeta del proyecto:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/run_pipeline.py
```

En Windows, el comando de activación es `.venv\Scripts\activate`.

El script ejecuta las 58 celdas de Python, guarda sus salidas de texto en el notebook y genera **32 figuras** en `resultados/`. Después de instalar las dependencias, esta parte funciona sin conexión.

Para abrirlo en JupyterLab:

```sh
python -m pip install -r requirements-notebook.txt
python -m jupyterlab IP1_notebook.ipynb
```

Usar **Restart Kernel and Run All Cells** para ejecutar todo en orden. En GitHub, las comparaciones también se pueden ver en este README y en la carpeta `resultados/`.

## Cómo está organizado

```text
.
├── IP1_notebook.ipynb
├── img/                         # Fotos a la resolución de trabajo
├── resultados/                  # Gráficos y métricas
├── scripts/
│   ├── run_pipeline.py
│   └── download_calibration.py
├── tests/test_algorithms.py
├── requirements.txt
├── requirements-notebook.txt
├── VALIDATION.md
└── DATA_SOURCES.md
```

El notebook tiene siete partes: color, filtrado, distorsión radial, aberración cromática, bordes, contraste y segmentación, además de la carga de datos y las conclusiones.

## Calibración con tablero

La calibración es opcional. Si `img/calibracion/` no contiene imágenes, el resto del notebook sigue funcionando. Para probarla con las muestras de OpenCV 4.12.0:

```sh
python scripts/download_calibration.py
python scripts/run_pipeline.py
```

La descarga necesita conexión y guarda las muestras junto con su licencia en una carpeta excluida de Git. La calibración genera una figura adicional. También se pueden usar fotos propias de un tablero de **9×6 esquinas internas**, todas de la misma resolución.

Los parámetros obtenidos con las muestras corresponden a la cámara de esas imágenes. Para calibrar la cámara de las fotos del proyecto harían falta capturas del tablero hechas con esa misma cámara.

## Pruebas

```sh
python -m unittest discover -s tests -v
```

Hay seis pruebas con entradas sintéticas: comprueban la distorsión nula, la corrección radial en ambos signos, Otsu, la segmentación del rojo, la repetibilidad del ruido y la conservación del canal verde en la simulación axial. Los detalles de la ejecución local están en [`VALIDATION.md`](VALIDATION.md).

## Lo que falta por probar

Las seis fotos sirven para explorar las técnicas, pero son pocas para evaluar si los parámetros funcionan en otras escenas. La segmentación todavía no se compara con máscaras anotadas.

Las aberraciones son simulaciones sencillas y la representación oponente es una transformación lineal, no el espacio oRGB completo. Tampoco se implementa deconvolución de Wiener. En las fotos reales sin referencia, la nitidez aparente y la varianza del Laplaciano deben interpretarse con cuidado: también cambian con la textura y el ruido.

Una continuación sería ampliar el dataset, medir la segmentación con máscaras de referencia y calibrar una cámara propia reservando imágenes para validar el resultado.

## Datos y referencias

Las fotos incluidas son copias sin EXIF al 25 % del ancho y alto originales, que es la resolución usada en los experimentos. Su procedencia se explica en [`DATA_SOURCES.md`](DATA_SOURCES.md).

- [Modelo de cámara y calibración de OpenCV](https://docs.opencv.org/4.10.0/d9/d0c/group__calib3d.html).
- [Código de Canny en OpenCV 4.10.0](https://github.com/opencv/opencv/blob/4.10.0/modules/imgproc/src/canny.cpp). En el notebook se suaviza la imagen antes de aplicar Canny.
- [Muestras de OpenCV 4.12.0](https://github.com/opencv/opencv/tree/4.12.0/samples/data) y [licencia](https://github.com/opencv/opencv/blob/4.12.0/LICENSE).
