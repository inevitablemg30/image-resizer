Batch Image Resizer (Python + Pillow)

## Overview
This project provides a simple Python script to resize multiple images in batch.
It uses the os module to access files in a folder and Pillow (PIL) to resize and save the images.
All images placed in the input_images folder will be processed and saved into output_images.

## Features

1. Resize all images in a folder at once
2. Supports .jpg, .jpeg, and .png
3. Automatically creates the output folder
4. Easy to customize size and format

## Folder Structure
project/
│── main.py
│── input_images/      # Place your images here
│── output_images/     # Resized images will be saved here

## Requirements
Install Pillow: pip install pillow

## How to Use
1. Create two folders: input_images and output_images
2. Place all images you want to resize into input_images
3. Run the script: python main.py
4. Resized images will be saved inside output_images