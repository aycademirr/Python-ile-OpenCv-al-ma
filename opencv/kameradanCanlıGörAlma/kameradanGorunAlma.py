import cv2
import numpy as np

kamera=cv2.VideoCapture(0) #0 denilirse kendi bil. kameramı, 1 denilirse usbde tanımlı kamera,2 ise videodan alınır.

while True:
    ret,gorontu=kamera.read()  #kameranın çalışıp çalışmadığını ret değişkeni kontrol eder.

    cv2.imshow("demir",gorontu)

    if cv2.waitKey(0) & 0xFF==ord('q'):   #waitkey kameranın kaç sn bekleyeceğini söyler q ise çıkış işlmeini sağlar.
        break

    kamera.release()

    cv2.destroyAllWindows()