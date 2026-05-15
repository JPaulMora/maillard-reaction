# Cookie color analysis

Original project from **~2019**, built for the **Ecuaciones Diferenciales** (Differential Equations) course.

A small script that computes the average color (RGB and HEX) of numbered cookie images from `1.png` through `20.png`.

## Maillard reaction model

![Logistic model of cookie browning](maillard-reaction-equation.png)

Cookies brown during baking through the **Maillard reaction**: amino acids and reducing sugars react to form melanoidins, which produce the golden-to-dark brown colors on the surface. Browning does not proceed at a constant rate—it starts slowly, speeds up in the middle of baking, then levels off as the crust approaches a maximum darkness.

For the course project, that saturation behavior was modeled as logistic growth:

```
x(t) = 260 / (1 + 259·e^(0.4t))
```

Here `x(t)` stands in for a color-related quantity over baking time `t`. The numbered cookie photos and `analyzeColor.py` measurements tie that differential-equations model to real observed browning across the samples.

## Contents

- `analyzeColor.py` — reads `1.png` … `20.png`, prints average color and RGB vector magnitude
- `maillard-reaction-equation.png` — logistic model used for browning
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
