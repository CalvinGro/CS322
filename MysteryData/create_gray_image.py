import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('Mystery2.csv', header=None)


row_count, col_count = df.shape

print(row_count)
print(col_count)



plt.imsave(
    "image2.png",
    df.to_numpy(),
    cmap="gray",
    vmin=df.to_numpy().min(),
    vmax=df.to_numpy().max()
)

