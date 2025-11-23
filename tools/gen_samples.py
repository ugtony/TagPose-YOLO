import cv2
import numpy as np
import os
import random

OUTPUT_DIR = "datasets/raw_images"
NUM_SAMPLES = 10
IMG_SIZE = 640

def create_sample(idx):
    img = np.ones((IMG_SIZE, IMG_SIZE, 3), dtype=np.uint8) * 255
    w, h = random.randint(100, 300), random.randint(50, 150)
    cx, cy = random.randint(200, 440), random.randint(200, 440)
    angle = random.randint(0, 360)
    
    rect = ((cx, cy), (w, h), angle)
    box = np.int0(cv2.boxPoints(rect))
    color = (random.randint(50, 200), random.randint(50, 200), random.randint(50, 200))
    cv2.drawContours(img, [box], 0, color, -1)
    
    filename = os.path.join(OUTPUT_DIR, f"sample_{idx:03d}.jpg")
    cv2.imwrite(filename, img)
    print(f"Generated: {filename}")

if __name__ == "__main__":
    if not os.path.exists(OUTPUT_DIR): os.makedirs(OUTPUT_DIR)
    for i in range(NUM_SAMPLES): create_sample(i)