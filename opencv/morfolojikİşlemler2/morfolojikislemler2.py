import cv2
import numpy as np

image=cv2.imread("ozgineer.png")
kernel = np.ones((5,5),np.uint8)

erosion = cv2.erode(image,kernel,iterations = 1)
dilation=cv2.dilate(erosion,kernel,iterations = 1) # dilation operatörü içerisie image değil erosion parametresini koyduk. bu sayede erosion üzerine dilation yaptı.

opening = cv2.morphologyEx(image,cv2.MORPH_OPEN,kernel) #opening işlemi ilk erosion sonra ise dilation işlemlerini birleştirip  yapmayı sağlar.
closing=cv2.morphologyEx(image,cv2.MORPH_CLOSE,kernel)  #closing işlemi ilk dilation sonra ise erosion işlemlerini birleştirip  yapmayı sağlar

gradyan=cv2.morphologyEx(image,cv2.MORPH_GRADIENT,kernel)  #anlamı dilation - erosion olur. Sonuçta da boşluklu hali kalır.
tophat=cv2.morphologyEx(image,cv2.MORPH_TOPHAT,kernel)  #orijinal resimden opening işlemini çıkarır. burdaki görselde sadece gürültü kalır.
blackhat=cv2.morphologyEx(image,cv2.MORPH_BLACKHAT,kernel)  #orijinal resim ve closing arasındaki farkı çıkarır.

cv2.imshow("original",image)
cv2.imshow("dilation",dilation)
cv2.imshow("erosion",erosion)
cv2.imshow("opening",opening)
cv2.imshow("closing",closing)
cv2.imshow("gradyan",gradyan)
cv2.imshow("tophat",tophat)
cv2.imshow("blackhat",blackhat)

cv2.waitKey(0)
cv2.destroyAllWindows()