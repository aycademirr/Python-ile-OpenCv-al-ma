import cv2
import numpy as np

resim= cv2.imread("logo.jpeg",0)   #bu şekilde ,0 yaparak resmi siyah beya yaparız. kanal sayısı 1/3 azalır.

cv2.imshow("ornek",resim)

print(resim.size)    #resim boyutunu söyler
print(resim.dtype)   #resmin hangi tipte öğrenildiğini söyler.
print(resim.shape)   #genişlik, yükseklik, boyut hakkında bilgi verir.)
   #3 kanalın çarpımı da bize size bilgisini verir.



cv2.waitKey(0)
cv2.destroyAllWindows()
