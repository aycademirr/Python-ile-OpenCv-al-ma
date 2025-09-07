import cv2
import numpy as np

lostKate=cv2.imread("lostKate.jpg")
#bgr mantığına göre efekt eklerken mavi 0, yeşil 1, kırmızı ise 2 olur.
#lostKate[:,:,0]=20  #mavi efekt
#lostKate[:,:,1]=10  #yeşil efekt
#lostKate[:,:,2]=5  #kırmızı efekt

lostKate[150:500,350:600,0]=255

cv2.imshow("Lost Dizi Fotoğrafı", lostKate)








cv2.waitKey(0)  #pencerenin sabit şekilde kalmasını sağlar.
cv2.destroyAllWindows()