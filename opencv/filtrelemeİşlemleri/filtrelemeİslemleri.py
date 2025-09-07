from random import gauss

import cv2

#buradaki meanfilterın amacı gürültülü resmi daha yumuşak hale getirmektir.

image = cv2.imread('1.jpg')
meanFilter=cv2.blur(image,(3,3))
meanFilter2=cv2.blur(image,(5,5))
meanFilter3=cv2.blur(image,(7,7))

medianFilter=cv2.medianBlur(image,3)  #medianda orijinalliği daha çok koruyor.

gauss=cv2.GaussianBlur(image,(3,3),0)


cv2.imshow('orijinal resim', image)
cv2.imshow("meanFilter", meanFilter)
cv2.imshow("mean filter 5*5", meanFilter2)
cv2.imshow("mean filter 7*7", meanFilter3)

cv2.imshow("medianFilter", medianFilter)



cv2.waitKey(0)
cv2.destroyAllWindows()