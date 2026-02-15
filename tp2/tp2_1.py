import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
newImg = 255 * np.ones((274, 365, 3), np.uint8)
plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Image vide')
plt.axis('off')
plt.show()