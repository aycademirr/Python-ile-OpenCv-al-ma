import cv2
import numpy as np

image=cv2.imread("ozgineer.png")

kernel=np.ones((5,5),np.uint8)  # kernel görüntü işleme filtrelerinde kullanılan bir matristir.
                                    # np. ones ise 5×5 boyutunda, tüm elemanları 1 olan bir matris oluşturur.

erosion=cv2.dilate(image,kernel,iterations=1)   #görseldeki gürültüyü engeller. Yani görseli sadeleştirir.

dilation=cv2.dilate(image,kernel,iterations=1)  #görselde genişletme işlemini uygular. iterations ise işlemin 1 kez uygulacağını söyler.

cv2.imshow("image",image)
cv2.imshow("dilation",dilation)
cv2.imshow("erosion",erosion)

cv2.waitKey(0)
cv2.destroyAllWindows()