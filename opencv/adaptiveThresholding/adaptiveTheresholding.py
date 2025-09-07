import cv2

image = cv2.imread('parmak.jpg',0)

#simple tresholding
ret, thresh1 = cv2.threshold(image, 160, 255, cv2.THRESH_BINARY)

#adaptive theresholding
thresh2=cv2.adaptiveThreshold(image,255,cv2.ADAPTIVE_THRESH_MEAN_C,\
                              cv2.THRESH_BINARY,23,6)

cv2.imshow('original',image)
cv2.imshow('simple theresholding',thresh1)
cv2.imshow('tresh2',thresh2)

cv2.waitKey(0)
cv2.destroyAllWindows()

