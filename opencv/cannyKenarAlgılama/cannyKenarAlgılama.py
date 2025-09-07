import cv2
import numpy as np
from numba.cuda.cudaimpl import lower

image=cv2.imread('deniz.jpg')
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY) #gri yaptık resmi
blur=cv2.GaussianBlur(gray,(5,5),0)  #gürültüyü azaltır, kenarları yumuşatır.

def autoCanny(blur,sigma=0.33):
    median=np.median(blur)
    lower=int(max(0,(1.0-sigma)*median))
    upper=int(min(255,(1.0+sigma)*median))
    canny=cv2.Canny(blur,lower,upper)

    return canny

wide=cv2.Canny(blur,10,220)
tight=cv2.Canny(blur,200,230)
auto=autoCanny(blur)

cv2.imshow('blurred image',blur)
cv2.imshow("edges",np.hstack([wide,tight,auto]))   #tüm resimleri yan yana göstermeye yarar.


canny=cv2.Canny(blur,50,150)  #kenarları algılıyor.

cv2.imshow('blurred image',blur)
cv2.imshow('canny',canny)

cv2.waitKey(0)
cv2.destroyAllWindows()

