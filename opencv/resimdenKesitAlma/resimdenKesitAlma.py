import cv2
import numpy as np

resim = cv2.imread("galata.jpg")

kesit=resim[50:150,300:400,] #burada resimden bir kesit alınmıştır.
resim[500:600,500:600]=kesit   #burada ise resimden alınan kesit başka bir alana yapıştırılmıştır.

#resim[400:450,300:350,0]=255  #bu şekilde belli bir kesiti maviye boyar.
resim[400:450,300:350]= (0,150,255)  #bu şekilde ise turuncu renge boyar.


cv2.imshow("kesit alanı",kesit)


cv2.imshow("Galata", resim)

cv2.waitKey(0)
cv2.destroyAllWindows()