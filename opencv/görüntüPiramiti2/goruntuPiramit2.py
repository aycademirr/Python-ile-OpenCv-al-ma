import cv2 as cv  #astan sonra gelen kısım artık nasıl adlandıracağımızı belirlemeyi sağlar.
import numpy as np


resim=np.zeros((300,300,3),dtype="uint8")  #bu şekilde en baştan 0 dan bir shape üretmiş oluyoruz.

print(resim)

cv.waitKey(0)
cv.destroyAllWindows()
