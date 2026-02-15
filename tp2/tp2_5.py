import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

newImg = 255 * np.ones((274, 365, 3), np.uint8)
points = np.array([[200, 25], [240, 50], [270, 90], [270, 50]], np.int32)
points = points.reshape((-1, 1, 2))
cv.polylines(newImg, [points, points + 80], True, (100, 100, 100), 2)
plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Polygones')
plt.axis('off')
plt.show()