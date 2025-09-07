import cv2
image = cv2.imread('renkli.jpg',0)

ret, thresh1 = cv2.threshold(image,127,255,cv2.THRESH_BINARY)  #burada eşikleme yaparız. piksel değeri 127 den küçükse siyah büyükse 255 olur.
ret, thresh2 = cv2.threshold(image,127,255,cv2.THRESH_BINARY_INV)  #burada farklı bir tresh kullanırız. Sadece tresh değişir.
ret, thresh3 = cv2.threshold(image,127,255,cv2.THRESH_OTSU)

cv2.imshow('orijinal',image)
cv2.imshow('thresh1',thresh1)
cv2.imshow('thresh2',thresh2)
cv2.imshow('thresh3',thresh3)

cv2.waitKey(0)
cv2.destroyAllWindows()