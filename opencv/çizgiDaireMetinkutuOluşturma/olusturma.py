import cv2
import numpy as np
from astropy.utils.metadata.utils import dtype

resim=np.zeros((300,300,3),dtype="uint8")  #shape ile yükseklik, genişlik ve kanal sayısını oluştururuz.

cv2.line(resim,(0,0),(100,100),(0,0,255),3)  #çizginin hangi kordinatlardan başlayıp bittiği, rengi ve en 3 de kalınlığını oluşturur.

cv2.circle(resim,(150,150),25,(0,255,0),2)  #aynı şekilde yarı çapını da ayarlayarak bir çember oluştu.

cv2.putText(resim,"AYCA demir",(100,250),cv2.FONT_HERSHEY_PLAIN,4,(255,0,0),5)
#put texte yazıyı oluşturup (org nerede bulunacağı, bir sonraki ise yazı stilini oluşturdu, en son ise renk kalınlık belirleyip bitti.

cv2.imshow("deneme line",resim)

cv2.waitKey(0)
cv2.destroyAllWindows()