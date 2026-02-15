import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('pic.png', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load image. Check the file path.")
else:

    plt.figure(figsize=(5,5))
    plt.imshow(image, cmap='gray')
    plt.title('Image Originale En Niveaux De Gris')
    plt.axis('off')
    plt.show()
    cv2.destroyAllWindows()
    plt.close('all')