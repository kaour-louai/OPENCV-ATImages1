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
    plt.figure(figsize=(10,5))
    for i in range(6):
        plt.subplot(2,3,i+1)
        plt.imshow(image[i])
        plt.title(titles[i])
        plt.axis('off')
    plt.tight_layout()
    plt.show()

    cv2.destroyAllWindows()
    plt.close('all')