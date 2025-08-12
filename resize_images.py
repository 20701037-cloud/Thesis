import os
from PIL import Image
import sys

def resize_images_in_folder(root_folder, target_size=(224, 224)):
    """
    Recursively finds all images in a folder and its subfolders
    and resizes them to the target size, overwriting the originals.
    """
    image_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
    image_count = 0
    resized_count = 0

    print(f"Starting image resizing in '{root_folder}'...")
    
    # os.walk traverses the directory tree top-down
    for dirpath, _, filenames in os.walk(root_folder):
        for filename in filenames:
            # Check if the file is an image
            if filename.lower().endswith(image_extensions):
                image_count += 1
                file_path = os.path.join(dirpath, filename)
                
                try:
                    # Open the image
                    with Image.open(file_path) as img:
                        # Check if the image is already the correct size
                        if img.size == target_size:
                            # Optional: uncomment to see which files are skipped
                            # print(f"Skipping {file_path}, already {target_size}")
                            continue

                        # Resize the image - LANCZOS provides high-quality downsampling
                        img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
                        
                        # Overwrite the original file
                        img_resized.save(file_path)
                        resized_count += 1
                        
                        # Print progress to the console
                        sys.stdout.write(f"\rProcessed: {resized_count}/{image_count} images. Last resized: {filename}")
                        sys.stdout.flush()

                except Exception as e:
                    print(f"\nError processing {file_path}: {e}")

    print(f"\n\nResizing complete.")
    print(f"Total images found: {image_count}")
    print(f"Total images resized: {resized_count}")

# --- Main execution ---
if __name__ == "__main__":
    # Set the path to the main folder containing your fold directories
    main_directory = "CV_Folds"
    
    if not os.path.isdir(main_directory):
        print(f"Error: Directory '{main_directory}' not found. Please make sure this script is in the correct location.")
    else:
        resize_images_in_folder(main_directory)