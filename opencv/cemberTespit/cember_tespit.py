import cv2
import numpy as np
import os

# Çalışma dizinindeki resmi yükle
image_path = "cember_tespit.jpg"

# Resmi oku
image = cv2.imread(image_path)

# Resmin başarıyla yüklenip yüklenmediğini kontrol et
if image is None:
    print(f"Hata: '{image_path}' dosyası bulunamadı! Dosya adını ve bulunduğu klasörü kontrol et.")
    exit()

# Gri tonlamaya çevir ve bulanıklaştır
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = cv2.medianBlur(gray, 5)

# Hough Circle Transform ile çemberleri tespit et
circles = cv2.HoughCircles(
    gray,
    cv2.HOUGH_GRADIENT,
    dp=1.2,           # Çözünürlük ölçeği (1.2 genellikle iyi çalışır)
    minDist=80,       # Çemberler arasındaki minimum mesafe (çok düşük olursa fazla çember çıkar)
    param1=100,       # Canny kenar algılama için üst eşik
    param2=50,        # Çember merkezi tespit hassasiyeti (çok düşük olursa fazla çember çıkar)
    minRadius=30,     # Minimum çember yarıçapı
    maxRadius=90      # Maksimum çember yarıçapı
)

# Çemberleri filtreleyerek gereksizleri kaldır
output = image.copy()
filtered_circles = []

if circles is not None:
    circles = np.uint16(np.around(circles))

    for i in circles[0, :]:
        x, y, r = i
        # Eğer çok yakın bir çember varsa ekleme
        if not any(np.linalg.norm(np.array((x, y)) - np.array((cx, cy))) < 30 for cx, cy, _ in filtered_circles):
            filtered_circles.append((x, y, r))
            cv2.circle(output, (x, y), r, (0, 255, 0), 2)  # Dış çember
            cv2.circle(output, (x, y), 2, (0, 0, 255), 3)  # Merkez noktası

# Eğer çember bulunduysa sonucu göster
if filtered_circles:
    print(f"{len(filtered_circles)} çember tespit edildi.")
    cv2.imshow("Detected Circles", output)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Hiç çember tespit edilemedi!")
