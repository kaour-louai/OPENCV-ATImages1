import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

newImg = 255 * np.ones((274, 365, 3), np.uint8)
cv.rectangle(newImg, (10, 100), (100, 150), (0, 255, 255), -1)
cv.rectangle(newImg, (110, 200), (200, 250), (255, 0, 0), 1)

plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Rectangles')
plt.axis('off')
plt.show()