import cv2
import numpy as np

# Yaklaşık bir çap değeri belirliyoruz.
KNOWN_DIAMETER = 6.7  # Gerçek çap (cm cinsinden)

# Kamera odak uzunluğu (kalibrasyon ile belirlenmeli)
KNOWN_FOCAL_LENGTH = 500  # Bu değer kalibrasyonla hesaplanır.

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Kamera görüntüsü yok")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)

    # Çember tespit işlemi
    circles = cv2.HoughCircles(
        gray, cv2.HOUGH_GRADIENT, dp=1.2, minDist=80,
        param1=100, param2=50, minRadius=20, maxRadius=150
    )

    if circles is not None:
        circles = np.uint16(np.around(circles))
        for i in circles[0, :]:  # Döngüyü doğru konuma aldık
            x, y, r = i
            detected_diameter = r * 2  # Çemberin çapı (piksel cinsinden)

            # Mesafeyi hesaplama
            if detected_diameter > 0:  # Bölme hatasını önlemek için
                distance = (KNOWN_DIAMETER * KNOWN_FOCAL_LENGTH) / detected_diameter
            else:
                distance = 0

            # Çemberi çizim işlemi
            cv2.circle(frame, (x, y), r, (0, 255, 0), 2)
            cv2.circle(frame, (x, y), 5, (255, 0, 0), -1)  # Merkez noktası

            # Mesafeyi ekrana yazdırma
            cv2.putText(frame, f"Çember uzaklık: {distance:.2f} cm", (x - 40, y - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    cv2.imshow("Detected Circles & Distance", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
