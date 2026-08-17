import cv2
from google.colab.patches import cv2_imshow

# Memuat gambar
image = cv2.imread('alamat_ke_gambar.jpg')

# Teks
text = "Meme buatan saya"

# Jenis huruf
font = cv2.FONT_HERSHEY_SIMPLEX

# Ukuran huruf
font_scale = 1

# Warna putih (BGR)
color = (255, 255, 255)

# Ketebalan
thickness = 2

# Posisi teks (x, y)
x = 50
y = 100

# Menambahkan teks
image_with_text = cv2.putText(
    image,
    text,
    (x, y),
    font,
    font_scale,
    color,
    thickness,
    cv2.LINE_AA
)

# Menampilkan gambar di Google Colab
cv2_imshow(image_with_text)

# Menyimpan gambar
cv2.imwrite('meme_saya.jpg', image_with_text)