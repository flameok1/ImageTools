import os
from PIL import Image

# Install Pillow if not available
# pip install Pillow


def resize_images_in_folder(folder_path, output_folder, size=(256, 256)):
    """
    Resize all images in the specified folder to the given size.

    Args:
        folder_path (str): Path to the folder containing images
        output_folder (str): Path to save resized images
        size (tuple): Target size (width, height)
    """
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    # Supported image extensions
    image_extensions = [".jpg", ".jpeg", ".png", ".bmp", ".gif", ".tiff"]

    # Get list of all files in the folder
    files = os.listdir(folder_path)

    # Filter image files
    image_files = [
        f for f in files if os.path.splitext(f)[1].lower() in image_extensions
    ]

    if not image_files:
        print(f"No images found in {folder_path}")
        return

    # Process each image
    for i, image_file in enumerate(image_files, 1):
        try:
            # Open image
            img_path = os.path.join(folder_path, image_file)
            with Image.open(img_path) as img:
                # Resize image
                img_resized = img.resize(size, Image.Resampling.LANCZOS)

                # Create output path
                base_name = os.path.splitext(image_file)[0]
                output_path = os.path.join(
                    output_folder,
                    f"{base_name}_256x256{os.path.splitext(image_file)[1]}",
                )

                # Save resized image
                img_resized.save(output_path)

                print(f"Processed {i}/{len(image_files)}: {image_file} → {output_path}")

        except Exception as e:
            print(f"Error processing {image_file}: {e}")

    print(f"\nSuccessfully processed {len(image_files)} images")


if __name__ == "__main__":
    # Current working directory
    current_dir = os.getcwd()

    # Input and output folders
    input_folder = os.path.join(current_dir, "resize_images")
    output_folder = os.path.join(current_dir, "resized_images")

    print("Image Resizer")
    print("=" * 30)
    print(f"Input folder: {input_folder}")
    print(f"Output folder: {output_folder}")
    print("=" * 30)

    # Resize images
    resize_images_in_folder(input_folder, output_folder)

    print("\nImage resizing complete!")
