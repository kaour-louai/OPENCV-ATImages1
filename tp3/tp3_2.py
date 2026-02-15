import cv2
import numpy as np
import matplotlib.pyplot as plt

image = cv2.imread('pic.png', cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load image. Check the file path.")
else:

    hist = cv2.calcHist([image], [0], None, [256], [0, 256])

    plt.figure()
    plt.title('Hsitogramme (OpenCV)')
    plt.xlabel('Intensite (0-255)')
    plt.ylabel('Nombre de pixels')
    plt.plot(hist, color = 'black')
    plt.show()

    cv2.destroyAllWindows()
    plt.close('all')