import cv2
import numpy as np

resim1=cv2.imread("ozan.jpg")    ##resmin okunmasını sağlar.
resim2=cv2.imread("serenay.jpg")

cv2.imshow("serenay",resim1)  ##resmin normal bir şekilde gösterilmesini sağlar.
cv2.imshow("ozan",resim2)

toplam=cv2.add(resim1,resim2)   #iki resmi üst üste birleştirir.

agirlikliToplama=cv2.addWeighted(resim1,0.7,resim2,0.3,0)  #iki resmin hangi oranlarda birleşeceğini belirler.

cv2.imshow("toplanmış resimler",toplam)
cv2.imshow("agirlikli toplama",agirlikliToplama)


cv2.waitKey(0)
cv2.destroyAllWindows()