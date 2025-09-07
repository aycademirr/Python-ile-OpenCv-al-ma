import cv2
import numpy as np

kurtResmi = cv2.imread("kurt.jpg")

cv2.imshow("Kurt Resmi" , kurtResmi)  #resmin gösterilmesini sağlar.
print(kurtResmi[(230,80)])     #230 aşağıya, 80 sağa gidilince oluşan kordinatlar gösterilmiştir.

#eğer yukarıdaki gibi kordiantar belirtilmeseydi tüm kordinatlar çıkacaktı.

print("Resmin Boyutu: "+str(kurtResmi.size))
print("resmin özellikleri: "+str(kurtResmi.shape))
print("resmin veri tipini: "+str(kurtResmi.dtype))

cv2.waitKey(0)
cv2.destroyAllWindows()
