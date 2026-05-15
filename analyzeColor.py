import time

import cv2
import numpy as np

for photo in range(1, 21):
    time.sleep(0.5)
    myimg = cv2.imread(f"{photo}.png")
    avg_color_per_row = np.average(myimg, axis=0)
    avg_color = np.average(avg_color_per_row, axis=0)
    print(
        f"{photo}.png\n"
        f" Average HEX color: #{avg_color[2]:02x}{avg_color[1]:02x}{avg_color[0]:02x}\n"
        f" RGB Vector magnitude: {np.linalg.norm(avg_color):.2f}"
    )
