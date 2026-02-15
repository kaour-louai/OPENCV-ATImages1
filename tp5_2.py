import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

img = cv.imread('pic2.jpg')  # load as BGR
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

mean_val = np.mean(gray)
std_val = np.std(gray)
min_val = np.min(gray)
max_val = np.max(gray)
dynamic = max_val - min_val
var_val = np.var(gray)

print(f"Moyenne : {mean_val:.2f}")
print(f"Ecart-type : {std_val:.2f}")
print(f"Variance : {var_val:.2f}")
print(f"Dynamique : {dynamic:.2f}")

plt.show()
