from PIL import Image
import matplotlib.pyplot as plt

# membacagambar RGB
img = Image.open("ah.jpg").convert("RGB")

# konversi menjadi grayscale
gray = img.convert("L")

# menampilkan gambar
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title("Citra RGB")
plt.axis("off")
plt.subplot(1, 2, 2)
plt.imshow(gray, cmap="gray")
plt.axis("off")
plt.tight_layout()
plt.show()