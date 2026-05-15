# Cookie color analysis

Original project from **~2019**, built for the **Ecuaciones Diferenciales** (Differential Equations) course.

A small script that computes the average color (RGB and HEX) of numbered cookie images from `1.png` through `20.png`.

## Contents

- `analyzeColor.py` — reads `1.png` … `20.png`, prints average color and RGB vector magnitude
- `*.png` — sample images and analysis charts
- `Fotos Galletas Unedited/` — unedited source photos

## Requirements

- Python 3.9+
- Dependencies listed in `requirements.txt`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Place images `1.png` … `20.png` in the project root, then run:

```bash
python analyzeColor.py
```

Each image is processed with a 0.5 s pause between files. Output includes the average HEX color and the RGB vector magnitude.

## Notes

- OpenCV loads images in BGR order; the HEX values shown follow that channel order.
- The script was upgraded from Python 2 to Python 3; the initial commit preserves the original version.
