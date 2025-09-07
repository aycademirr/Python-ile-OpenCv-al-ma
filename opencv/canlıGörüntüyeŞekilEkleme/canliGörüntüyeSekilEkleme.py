import cv2
import numpy as np



kamera=cv2.VideoCapture(0)  #kendi kameramızdan görüntü alırken kullanılır.

while True:
    ret,gorontu=kamera.read()  #kameranın çalışıp çalışmadığını kontrol eder.

    cv2.rectangle(gorontu,(100,100),(200,200),(25,12,88),2)     #görüntünün içerisine sürekli olarak çizmeyi sağlar.
    cv2.line(gorontu,(0,0),(100,100),(255,0,0),1)  #çizgi
    cv2.circle(gorontu,(150,150),50,(80,150,35),1)   #daire

    cv2.putText(gorontu,"DEMIR",(220,220),cv2.FONT_HERSHEY_DUPLEX,1,(0,0,100),1)


    cv2.imshow("demir",gorontu)

    if cv2.waitKey(25) & 0xFF == ord("q"): #buradaki 25 ise kaç saniyede bir görüntü çektiğini bize söyler. 25 değilde daha büyük bir sayı olsa görüntü daha yavaş aktarılır.
        break

kamera.release() #kameradan çıkma sağlanır.

cv2.destroyAllWindows()