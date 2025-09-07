import cv2

camera = cv2.VideoCapture(0) #kendi kameramıza ulaşıyoruz.

width=int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))
height=int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))

print(width,height)  #yukarıda da görüldüğü gübi kameradan alınan yükseklik ve genişlik yazılır.

fourcc= cv2.VideoWriter_fourcc(*'MP4V')  #video kayıt
writer = cv2.VideoWriter('kayıt.mp4', fourcc, 20.0 , (width,height))  #kayıt sırasındaki hız yükseklik gibi değişkenleri tanımladık.

while True:
    ret, frame = camera.read()
    writer.write(frame)
    cv2.imshow('Kayıt Videosu', frame)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

camera.release()
writer.release()  #yazıcının da kamera gibi durması için relase yaparız.
cv2.destroyAllWindows()