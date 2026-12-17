import numpy as np
from PIL import Image

# Membaca Gambar
img = Image.open("rurisinaga.jpg").convert("RGB")

# mengubah bambar menjadi array
img_array = np.array(img)

# menampilkan informasi array
print("Dimensi array:", img_array.shape)
print("Jumlah pixel:", img_array.shape[0] * img_array.shape[1])

# menampilkan nilai pixel pada koordiinat tertentu
print("nilai pixel [100,100]:", img_array[100,100])

# menampilkan matriks pixel
print("matrix pixel:")
print(img_array[0:5, 0:5])