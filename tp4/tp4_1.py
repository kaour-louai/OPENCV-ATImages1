import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

image = cv.imread('pic2.jpg', cv.IMREAD_GRAYSCALE)
egalisee = cv.equalizeHist(image)
plt.figure(figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(image,cmap='gray')
plt.title("originale")
plt.axis('off')
plt.show()

plt.subplot(1,2,2)
plt.imshow(egalisee,cmap='gray')
plt.title("apres egalisation")
plt.axis('off')
plt.show()

plt.figure()
plt.hist(image.ravel(), bins=256, range=[0,256],color='gray',label='Avant')
plt.hist(egalisee.ravel(), bins=256, range=[0,256],color='red',alpha=0.5,label='Apres')
plt.legend()
plt.title('Comparaison des histgrammes')
plt.show()