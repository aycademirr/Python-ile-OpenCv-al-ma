import cv2
import numpy as np

resim=cv2.imread("joker.jpg")  #ilk olarak resmi bu şekilde okuruz.

resim[50,30]=[255,255,255]
#resmin 50 aşağı 30 sağa olan kısmı beyaz renge boyanır.
#(beyaz renge boyanmasının nedeni 255,255,255 beyaz renge eşittir.)


for i in range(100):
    resim[70,i]=[255,255,255]
#burada ise resmin 70 br aşağısından 100. brime kadar beyaza boyanması sağlanır.


cv2.imshow("joker",resim)  #resmi göstermeyi sağlar.

cv2.waitKey(0)
cv2.destroyAllWindows()