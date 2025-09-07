import cv2
import numpy as np
import math

#açı hesaplama fonksiyonu bud
def get_angle(rect):
    _, _, angle = rect  # Dikdörtgenin açısını bu kodla alıyoruz.
    if angle < -45:
        angle += 90  # Açıyı pozitif yapmak için tekrar düzeltiliyor.
    return angle


def main():
    cap = cv2.VideoCapture(0)  #kamera

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)  # Gri tonlamaya çevir
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)  # Gürültüyü azalt
        edges = cv2.Canny(blurred, 50, 150)  # Kenar tespiti

        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)       #didörtgen algılama yapar. kenarları respit edip konturu bulur.

        best_angle = None   #en büyük dikdörtgeni seçmeyi sağlar.
        for contour in contours:
            if cv2.contourArea(contour) > 1000:  #1000 den küçükse önemsiz şekil olarak algılanır.
                rect = cv2.minAreaRect(contour)
                angle = get_angle(rect)

                box = cv2.boxPoints(rect)  # Dikdörtgenin köşe noktalarını almayı sağlar.
                box = np.intp(box)   #dikdörtgen açısını döndürür.
                cv2.drawContours(frame, [box], 0, (0, 255, 0), 2)    #dikdörtgeni öizer

                best_angle = angle  # En son bulunan açıyı saklanır.

        if best_angle is not None:
            cv2.putText(frame, f"Aci: {best_angle:.2f} derece", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

        cv2.imshow("Kamera", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()            