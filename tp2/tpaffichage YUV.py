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
    
    Y, U, V = cv2.split(img_yuv)

    plt.figure(figsize=(10,6))
    plt.subplot(2,2,1); plt.imshow(img_hls); plt.title('Image YUV'); plt.axis('off')
    plt.subplot(2,2,2); plt.imshow(Y, cmap='gray'); plt.title('Y (Lumainance)'); plt.axis('off')
    plt.subplot(2,2,3); plt.imshow(U, cmap='gray'); plt.title('U (Chrominance)'); plt.axis('off')
    plt.subplot(2,2,4); plt.imshow(V, cmap='gray'); plt.title('V (Chrominance)'); plt.axis('off')

    plt.tight_layout()
    plt.show()

    cv2.destroyAllWindows()
    plt.close('all')