import cv2
import numpy as np
import matplotlib.pyplot as plt

image_couleur = cv2.imread('pic.png')
image_couleur = cv2.cvtColor(image_couleur, cv2.COLOR_BGR2RGB)

if image_couleur is None:
    print("Error: Could not load image. Check the file path.")
else:

    colors = ('r', 'g', 'b')
    plt.figure()
    for i, col in enumerate(colors):
        hist = cv2.calcHist([image_couleur], [i], None, [256], [0,256])
        plt.plot(hist, color=col)
    plt.title("Histogramme Des Canaux R, G, B")
    plt.xlabel("Intensite")
    plt.ylabel("Nombre de Pixels")
    plt.show()

    cv2.destroyAllWindows()
    plt.close('all')