import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('pic.png', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load image. Check the file path.")
else:

    def afficher_image_et_hist(img, titre):
        hist = cv2.calcHist([img],[0],None,[256],[0, 256])
        plt.figure(figsize=(10,4))
        plt.subplot(1,2,1)
        plt.imshow(img, cmap='gray')
        plt.title(titre)
        plt.axis('off')
        plt.subplot(1,2,2)
        plt.plot(hist, color='black')
        plt.title('Histogramme')
        plt.show()

    sombre = cv2.convertScaleAbs(image, alpha=0.5, beta =-40)
    claire = cv2.convertScaleAbs(image, alpha=0.5, beta =170)
    afficher_image_et_hist(sombre, 'Image sombre')
    afficher_image_et_hist(claire, 'Image claire')

    cv2.destroyAllWindows()
    plt.close('all')