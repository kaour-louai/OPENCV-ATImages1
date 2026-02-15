import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('pic.png')  # load as BGR
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(cv.cvtColor(img, cv.COLOR_BGR2RGB))
plt.title("Image Originale")
plt.axis('off')

plt.subplot(1,2,2)
plt.hist(gray.ravel(), 256, [0,256])
plt.title("Histogramme (niveaux de gris)")
plt.xlabel("Intensité")
plt.ylabel("Nombre de pixels")

plt.show()
