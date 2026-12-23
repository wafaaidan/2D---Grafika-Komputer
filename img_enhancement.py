import cv2
import numpy as np
import matplotlib.pyplot as plt
print("versi OpenCV", cv2.__version__)
print("versi Numpy", np.__version__)
# Image Enhancement - Olah Brightness

# 1. Baca gambar berwarna (format BGR -> konversi ke RGB untuk tampilan)
# img_bgr = cv2.imread("sidious.jpg")

# img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

# # 2. Konversi BGR -> HSV dan ambil kanal V (Value / Kecerahan)
# img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
# h, s, v = cv2.split(img_hsv)

# # 3. Naikkan brightness
# brightness_offset = 30  # Atur angka positif 

# # 4. Gabungkan kembali ke BGR -> RGB untuk tampilan berdampingan
# # g(x,y) = clip(f(x,y) + β, 0, 255)
# bright_bgr = np.clip(img_bgr.astype(np.int16) + brightness_offset, 0, 255).astype(np.uint8) 
# bright_rgb = cv2.cvtColor(bright_bgr, cv2.COLOR_BGR2RGB)
# res = np.hstack((img_rgb, bright_rgb))

# v_orig = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)[:, :, 2]
# v_bright = cv2.cvtColor(bright_bgr, cv2.COLOR_BGR2HSV)[:, :, 2]

# # 5. Hitung histogram kanal V (sebelum vs sesudah) menggunakan NumPy
# hist_orig, bins = np.histogram(v.ravel(), bins=256, range=(0, 256))
# hist_bright, _ = np.histogram(v_bright.ravel(), bins=256, range=(0, 255))
# bin_centers = bins[:-1]

# # 6. Tampilkan gambar (atas) dan grafik perbandingan histogram (bawah)
# fig, axes = plt.subplots(2, 1, figsize=(10, 8), gridspec_kw={"height_ratios": [1.2, 1]})

# axes[0].imshow(res)
# axes[0].set_title(f"Original vs Brightened (+{brightness_offset} on V Channel)")
# axes[0].axis("off")

# axes[1].plot(bin_centers, hist_orig, label="Original (Kanal V)", color="dimgray", linewidth=1.8)
# axes[1].fill_between(bin_centers, hist_orig, color="dimgray", alpha=0.25)

# axes[1].plot(
#     bin_centers, 
#     hist_bright, 
#     label=f"Brightened +{brightness_offset} (Kanal V)", color="darkorange", linewidth=1.8)
# axes[1].fill_between(bin_centers, hist_bright, color="darkorange", alpha=0.25)

# axes[1].set_title("Perbandingan Histogram Kanal Kecerahan (V)")
# axes[1].set_xlabel("Intensitas Piksel (0 - 255)")
# axes[1].set_ylabel("Jumlah Piksel")
# axes[1].set_xlim(0, 255)
# axes[1].legend()
# axes[1].grid(True, linestyle="--", alpha=0.4)

# plt.tight_layout()
# plt.show()

#Image Enhancement - Olah Contrast

# 1. Baca gambar berwarna (tanpa flag 0 -> format BGR)
def change_contrast_linear(img_bgr, alpha=1.5, center=128.0):
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    f = v.astype(np.float32)
    g = np.clip(alpha * (f - center) + center, 0.0, 255.0).astype(np.uint8)

    out_bgr = cv2.cvtColor(cv2.merge((h, s, g)), cv2.COLOR_HSV2BGR)
    return out_bgr, v, g


# 1. Baca gambar berwarna (format BGR)
img_bgr = cv2.imread("thebeatles.jpeg")

# 2. Terapkan kontras linear (alpha > 1 untuk menaikkan kontras)
alpha = 1.6
center = 128.0  
out_bgr, v_orig, v_new = change_contrast_linear(img_bgr, alpha=alpha, center=center)

# 3. Konversi BGR -> RGB & gabungkan berdampingan dengan np.hstack
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
out_rgb = cv2.cvtColor(out_bgr, cv2.COLOR_BGR2RGB)
res = np.hstack((img_rgb, out_rgb))

# 4. Hitung histogram kanal V (sebelum vs sesudah) menggunakan NumPy
hist_orig, bins = np.histogram(v_orig.ravel(), bins=256, range=(0, 256))
hist_new, _ = np.histogram(v_new.ravel(), bins=256, range=(0, 256))
bin_centers = bins[:-1]

# 5. Tampilkan gambar (atas) dan grafik perbandingan histogram (bawah)
fig, axes = plt.subplots(2, 1, figsize=(10, 8), gridspec_kw={"height_ratios": [1.2, 1]})

axes[0].imshow(res)
axes[0].set_title(f"Original vs Linear Contrast (alpha={alpha}, c={center})")
axes[0].axis("off")

axes[1].plot(bin_centers, hist_orig, label="Original (Kanal V)", color="dimgray", linewidth=1.8)
axes[1].fill_between(bin_centers, hist_orig, color="dimgray", alpha=0.25)

axes[1].plot(
    bin_centers, 
    hist_new, label=f"Linear Contrast alpha={alpha} (Kanal V)", color="royalblue", linewidth=1.8)
axes[1].fill_between(bin_centers, hist_new, color="royalblue", alpha=0.25)

axes[1].set_title("Perbandingan Histogram Kanal Kecerahan (V)")
axes[1].set_xlabel("Intensitas Piksel (0 - 255)")
axes[1].set_ylabel("Jumlah Piksel")
axes[1].set_xlim(0, 255)
axes[1].legend()
axes[1].grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.show()