import cv2
coordinates_file="/kaggle/input/competitions/amia-public-challenge-2026/train.csv"
import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np
df = pd.read_csv(coordinates_file)
from PIL import Image

dirname = '/kaggle/input/competitions/amia-public-challenge-2026/train/train'
i = 0

for image in os.listdir(dirname):
    if not image.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        continue
        
    img_path = os.path.join(dirname, image)
    
    # Load the image using matplotlib
    img = mpimg.imread(img_path)
    df_image = df[df['image_id'] == image]
    df_image_coor=df_image[["x_min","y_min","x_max","y_max"]]
    cv2.putText(img, f"{image}", (df_image_coor.iloc[0]['x_min'], df_image_coor.iloc[0]['y_min']), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)
    # Create a notebook-friendly plot
    plt.figure(figsize=(6, 6))
    plt.imshow(img, cmap='gray')  # Chest X-rays look best in grayscale
    plt.title(image)
    plt.axis('off')  # Hide the pixel coordinate axes for a cleaner look
    plt.show()
    
    i += 1
    if i >= 5:  # Stops after showing 5 images
        break