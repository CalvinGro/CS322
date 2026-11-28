"""
Author      - Calvin Gross
Date        - 8/27/26
Modified    - 8/31/26
Title       - Create Color Image.h
Project     - Mystery Images Assignment
Description - Preforms a very soft exponential mapping to color on the images.
"""


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv('Mystery3.csv', header=None)

values = df.to_numpy(dtype=float)

# Remove borders for color2
# values[:, :2] = 3
# values[ -2:, :] = 3

# Remove borders for color3
values[:, :20] = 32
values[:, -20:] = 32
values[-20:, :] = 32

# Top border removal for color3
for col_i in range(values.shape[1]):
    for row_i in range(25):
        if values[row_i, col_i] != 0:
            values[:row_i, col_i] = values[row_i, col_i]
            break


x = (values - values.min()) / (values.max() - values.min())

# This is the exponent value that is multipled with x. 
curve = 0.000001

scaled_to_255 = 255 * (np.exp(curve * x) - 1) / (np.exp(curve) - 1)

rev_255_scale = 255 - scaled_to_255

# These are the maps I mixed around for different images.
#np.zeros_like(scaled_to_255)
#np.round(255 - scaled_to_255)
#np.round(scaled_to_255)

red = np.round(scaled_to_255)
green = np.zeros_like(scaled_to_255)
blue = np.round(200 - scaled_to_255)

rgb = np.stack((red, green, blue), axis=2).astype(np.uint8)

plt.imsave("color3_.png", rgb)

