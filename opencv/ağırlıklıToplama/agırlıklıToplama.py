import cv2
import numpy as np

resim1=cv2.imread("teo.jpg")
resim2=cv2.imread("sebo.jpg")

print(resim1[100,200])
print(resim2[150,200])

cv2.imshow("teoman",resim1)
cv2.imshow("sebnem ferah",resim2)

print(resim1[100,200]+resim2[150,200])

cv2.waitKey(0)
cv2.destroyAllWindows()
