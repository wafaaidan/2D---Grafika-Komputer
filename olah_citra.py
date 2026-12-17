from PIL import Image
import matplotlib.pyplot as plt
# Membaca gambar
img = Image.open("rurisinaga.jpg")

# menampilkan Informasi gambar
print("Format:", img.format)
print("Mode:", img.mode)
print("Ukuran:", img.size)

# Menampilkan gambar
plt.imshow(img)
plt.title("Citra Asli")
plt.axis("off")
plt.show()