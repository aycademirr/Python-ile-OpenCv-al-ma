import cv2
import numpy as np

resim=cv2.imread("sawyer.jpg")

ikiKatBuyuk=cv2.pyrUp(resim)   #iki kat büyüten fonksiyon budur.
ikiKatKucuk=cv2.pyrDown(resim)


print("orijinal resim",resim.shape)
print("iki kat buyuk resim",ikiKatBuyuk.shape)   #shape fonksiyonu ile terminalde ne kadar büyüdüğüne bakarız.
print("iki kat küçük resim",ikiKatKucuk.shape)

cv2.imshow("orijinal resim",resim)
cv2.imshow("iki kat büyük resim",ikiKatBuyuk)
cv2.imshow("iki kat küçük resim",ikiKatKucuk)

cv2.waitKey(0)
cv2.destroyAllWindows()
