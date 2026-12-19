# Datos y procedencia

**Fotografías:** Omar Andrés Gordillo Garcia. Las seis imágenes de `img/*.png` proceden del dataset propio del IP1. Son copias a la resolución usada originalmente para los experimentos: 25 % de ancho y alto, mediante `cv2.INTER_AREA`, guardadas como PNG sin EXIF, GPS ni miniaturas de cámara. El notebook las carga sin volver a reducirlas. Las fotografías originales de alta resolución no se incluyen.

| Archivo | Escena y condición de adquisición |
| --- | --- |
| `flatlay_objetos.png` | Objetos cotidianos sobre una superficie |
| `molinillo_sombras.png` | Molinillo con sombras duras |
| `paulaner_contraluz.png` | Objeto a contraluz |
| `louvre_contraluz_poblada.png` | Arquitectura y escena exterior poblada |
| `sena_pocaluz.png` | Escena nocturna con poca luz |
| `barcelona_movimiento.png` | Calle con ciclistas; análisis exploratorio |

Estas etiquetas describen las condiciones de adquisición, no mediciones independientes del defecto dominante. Las marcas y objetos visibles forman parte de las escenas fotografiadas.

**Calibración opcional:** `scripts/download_calibration.py` descarga 13 imágenes `left*.jpg` del repositorio oficial [OpenCV 4.12.0](https://github.com/opencv/opencv/tree/4.12.0/samples/data). Conserva la licencia del repositorio junto a las muestras. Esa carpeta está excluida de Git. Las muestras son de terceros y no calibran la cámara de las seis fotografías propias. No se incluyen el enunciado de la asignatura, el informe académico ni archivos de otros integrantes.

El código y las fotografías propias todavía no tienen una licencia de reutilización. Las dependencias y las muestras de OpenCV conservan sus propias licencias.
