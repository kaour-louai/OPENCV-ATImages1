import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

newImg = 255 * np.ones((274, 365, 3), np.uint8)
cv.line(newImg, (0, 0), (264, 100), (0, 0, 255), 4)

plt.imshow(cv.cvtColor(newImg, cv.COLOR_BGR2RGB))
plt.title('Ligne diagonale')
plt.axis('off')
plt.show()