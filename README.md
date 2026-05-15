# Análisis de color de galletas

Proyecto original de **~2019**, desarrollado para el curso de **Ecuaciones Diferenciales**.

Script simple para calcular el color promedio (RGB y HEX) de imágenes de galletas numeradas del 1 al 20.

## Contenido

- `analyzeColor.py` — lee `1.png` … `20.png`, imprime color promedio y magnitud del vector RGB
- `*.png` — imágenes de muestra y gráficas del análisis
- `Fotos Galletas Unedited/` — fotos originales sin editar

## Requisitos

- Python 2.7 (el script usa sintaxis de `print` de Python 2)
- Dependencias en `requirements.txt`

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

Coloca las imágenes `1.png` … `20.png` en la raíz del proyecto y ejecuta:

```bash
python analyzeColor.py
```

Cada imagen se procesa con una pausa de 0,5 s entre archivos. La salida incluye el color HEX promedio y la magnitud del vector RGB.

## Notas

- OpenCV lee imágenes en orden BGR; el HEX mostrado sigue ese orden de canales.
- Para Python 3, cambia la línea del `print` por `print(...)` con paréntesis.
