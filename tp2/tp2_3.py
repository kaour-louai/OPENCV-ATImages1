import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

newImg = 255 * np.ones((274, 365, 3), np.uint8)
cv.circle(newImg, (180, 130), 20, (0, 255, 0), -1)
cv.ellipse(newImg, (250, 180), (30, 10), 30, 90, 360, (255, 0, 255), -1)

plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Cercle et ellipse')
plt.axis('off')
plt.show()