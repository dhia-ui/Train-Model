git import os
import random
from PIL import Image, ImageEnhance
from pathlib import Path

# Set up the source and destination directories
source_directory = r'C:\Users\dhiaguetiti\Desktop\projet stage\PFA\cheque\train\images'
destination_directory = r'C:\Users\dhiaguetiti\Desktop\projet stage\PFA\cheque\train\images'

# Create the destination directory if it doesn't exist
Path(destination_directory).mkdir(parents=True, exist_ok=True)

# Luminosity enhancement function (brightness adjustment)
def enhance_image(image):
    enhancer = ImageEnhance.Brightness(image)
    return enhancer.enhance(random.uniform(0.8, 1.2))  # Random brightness adjustment between 0.8 and 1.2

# Rotation function (small random rotation)
def rotate_image(image):
    angle = random.randint(-15, 15)  # Random rotation between -15 and 15 degrees
    return image.rotate(angle, expand=True)  # Expand ensures the full rotated image is visible

# Get all image files in the source directory
image_files = [f for f in os.listdir(source_directory) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.webp'))]
print(f"Found {len(image_files)} images in the source directory.")  # Log number of images found

# Loop through all image files
for image_name in image_files:
    image_path = os.path.join(source_directory, image_name)
    
    if os.path.isfile(image_path):
        # Load the image
        img = Image.open(image_path).convert("RGB")  # Convert to RGB to avoid RGBA issues
        
        # Apply brightness enhancement and rotation
        augmented_images = []
        for _ in range(2):  # Generate 5 augmented images
            augmented_img = enhance_image(img)  # Apply brightness adjustment
            augmented_img = rotate_image(augmented_img)  # Apply small rotation
            augmented_images.append(augmented_img)
        
        # Save all augmented images
        for i, augmented_img in enumerate(augmented_images):
            augmented_img_name = f"{os.path.splitext(image_name)[0]}_aug_{i+1}.jpg"
            augmented_img_path = os.path.join(destination_directory, augmented_img_name)
            augmented_img.convert("RGB").save(augmented_img_path, "JPEG")  # Convert before saving
        
        print(f"Augmented {image_name}")
