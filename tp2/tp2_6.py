import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

newImg = 0 * np.ones((274, 365, 3), np.uint8)
cv.putText(newImg, 'louai BOSS', (60, 150), cv.FONT_HERSHEY_PLAIN, 3, (0, 125, 0), 4)
plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Polygones')
plt.axis('off')
plt.show()