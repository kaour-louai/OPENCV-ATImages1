import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('pic2.jpg', cv.IMREAD_GRAYSCALE)
threshold = np.mean(img)
binary = (img > threshold).astype(np.uint8) * 255

plt.subplot(1,2,1)
plt.imshow(img,cmap='gray')
plt.title("Originale")
plt.axis('off')
plt.subplot(1,2,2)
plt.imshow(binary,cmap='gray')
plt.title("Binarisation moyenne")
plt.axis('off')
plt.show()
