import cv2
import os
import numpy as np

input_folder = "images_original"
output_folder = "images_augmented"

os.makedirs(output_folder, exist_ok=True)

for img_name in os.listdir(input_folder):

    img_path = os.path.join(input_folder, img_name)
    img = cv2.imread(img_path)

    if img is None:
        continue

    name = img_name.split(".")[0]

    # Resize
    resize = cv2.resize(img, (640, 640))
    cv2.imwrite(f"{output_folder}/{name}_resize.jpg", resize)

    # Blur
    blur = cv2.GaussianBlur(img, (7,7), 0)
    cv2.imwrite(f"{output_folder}/{name}_blur.jpg", blur)

    # Rotate
    (h,w) = img.shape[:2]
    center = (w//2, h//2)
    matrix = cv2.getRotationMatrix2D(center, 30, 1.0)
    rotate = cv2.warpAffine(img, matrix, (w,h))
    cv2.imwrite(f"{output_folder}/{name}_rotate.jpg", rotate)