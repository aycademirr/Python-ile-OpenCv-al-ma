import cv2
import numpy as np

resim=cv2.imread("sawyer.jpg")  #resmi grileşmesi , den sonra 0 ile de olur.

resimGri=cv2.cvtColor(resim,cv2.COLOR_BGR2GRAY)  #bu şekilde resmi grileştiriyoruz.

yukseklik,genislik,kanalSayisi=resim.shape   #bu shape sayesinde resim kanal sayıları belli olur. gri resmin kanal sayısı ise daima 1 dir.
print("Orijinal",yukseklik,genislik,kanalSayisi)



cv2.imshow("orijinal",resim)
cv2.imshow("grileştirilmiş resim",resimGri)

cv2.waitKey(0)
cv2.destroyAllWindows()