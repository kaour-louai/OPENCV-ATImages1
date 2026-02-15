import cv2
import matplotlib.pyplot as plt
import time

image = cv2.imread('pic.png')

img_hls = cv2.cvtColor(image, cv2.COLOR_BGR2HLS);
img_yuv = cv2.cvtColor(image, cv2.COLOR_BGR2YUV);
img_luv = cv2.cvtColor(image, cv2.COLOR_BGR2LUV);
img_lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB);
img_xyz = cv2.cvtColor(image, cv2.COLOR_BGR2XYZ);

if image is None:
    print("Error: Could not load image. Check the file path.")
else:

    # Now show OpenCV window
    images = [img_hls, img_yuv, img_luv, img_lab ,img_xyz]

    titles = ['RGB', 'HLS', 'YUV', 'LUV', 'LAB', 'XYZ']
    
    B, G, R = cv2.split(image)
    zeros = cv2.subtract(B-B,G)

    red_color = cv2.merge([zeros, zeros, R])
    green_color = cv2.merge([zeros, G, zeros])
    blue_color = cv2.merge([B, zeros, zeros])

    cv2.imshow('r',red_color)
    cv2.waitKey(0)
    cv2.imshow('g',green_color)
    cv2.waitKey(0)
    cv2.imshow('b',blue_color)
    cv2.waitKey(0)

    cv2.destroyAllWindows()
    plt.close('all')