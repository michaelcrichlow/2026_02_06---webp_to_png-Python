import os
from PIL import Image

def convert_webp_to_png(src_dir, dst_dir):
    # Make sure the destination directory exists
    os.makedirs(dst_dir, exist_ok=True)

    # Loop through all files in the source directory
    for filename in os.listdir(src_dir):
        if filename.lower().endswith(".webp"):
            src_path = os.path.join(src_dir, filename)
            dst_filename = os.path.splitext(filename)[0] + ".png"
            dst_path = os.path.join(dst_dir, dst_filename)

            # Open the .webp image and save as .png
            with Image.open(src_path) as img:
                img.save(dst_path, "PNG")
            print(f"Converted: {src_path} -> {dst_path}")

# Example usage:
source_directory = "C:/Users/mikec/Downloads/Settei- Kemono Jihen/3764438_bb0f57ad4e"
destination_directory = "C:/Users/mikec/Documents/png files/01"
convert_webp_to_png(source_directory, destination_directory)
