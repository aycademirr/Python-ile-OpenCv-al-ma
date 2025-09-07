import cv2
import numpy as np
from anyio import value

resim=cv2.imread("bloom.jpg")
aynalananResim=cv2.copyMakeBorder(resim,75,75,125,125,cv2.BORDER_REFLECT)
uzatilanResim=cv2.copyMakeBorder(resim,120,120,120,120,cv2.BORDER_REPLICATE)
tekrarResim=cv2.copyMakeBorder(resim,100,100,100,100,cv2.BORDER_WRAP)
sarilanResim=cv2.copyMakeBorder(resim,50,50,50,50,cv2.BORDER_CONSTANT)
                 #value(0,0,255)  bu şekilde kenarlığa renk verilebilir.

cv2.imshow("winx fotografi",aynalananResim)
cv2.imshow("uzatılan resim",uzatilanResim)
cv2.imshow("tekrarlanan resim",tekrarResim)
cv2.imshow("sarilan resim",sarilanResim)

cv2.waitKey(0)
cv2.destroyAllWindows()