import cv2
import numpy as np
from collections import deque

dq = deque(maxlen=3)

buffer_size=16
pts=deque(maxlen=buffer_size)

cv2.waitKey(0)
cv2.destroyAllWindows()         ##bu kısma sonradan tekrar bak.