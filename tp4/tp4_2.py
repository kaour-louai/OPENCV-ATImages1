import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('pic2.jpg', cv.IMREAD_GRAYSCALE)

clahe = cv.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))

img_clahe = clahe.apply(img)

plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(img,cmap='gray')
plt.title('img')
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(img_clahe,cmap='gray')
plt.title('img clahe')
plt.axis('off')
plt.show()

plt.figure()
plt.hist(img.ravel(),bins=256,range=[0,256],color='gray',label='avant')
plt.hist(img_clahe.ravel(),bins=256,range=[0,256],color='red',label='apres')
plt.legend()
plt.title("comparisont")
plt.show()