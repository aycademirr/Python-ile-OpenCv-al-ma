import cv2
import numpy as np

resim=cv2.imread("hababamSınıf.jpeg")


cv2.rectangle(resim,(50,100),(150,30),[0,0,255],3)
cv2.imshow("hababamSınıf",resim)

cv2.waitKey(0)
cv2.destroyAllWindows()