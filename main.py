import os
from PIL import Image

# Input and output folders
input_folder = "input_images"
output_folder = "output_images"

# Create output folder if not present
os.makedirs(output_folder, exist_ok=True)

# getting dimensions from user
height = int(input())
width = int(input())
new_size = (height, width)

# Loop through all files in input folder
for file in os.listdir(input_folder):
    if file.lower().endswith((".jpg", ".jpeg", ".png")):
        
        # Build full path
        input_path = os.path.join(input_folder, file)

        # Open image
        img = Image.open(input_path)

        # Resize image
        resized_img = img.resize(new_size)

        # Optional: convert to JPG
        output_file = os.path.splitext(file)[0] + ".jpg"

        # Save output
        output_path = os.path.join(output_folder, output_file)
        resized_img.save(output_path)

        print("Processed:", output_file)

print("Batch resizing and conversion completed!")
