import sys
import numpy as np
from skimage import io
from sklearn.cluster import KMeans


def compress_image(filename, n_colors=16):
    # Read image
    image = io.imread(filename)

    # Handle grayscale images
    if image.ndim == 2:
        raise ValueError("This script only supports RGB images.")

    rows, cols, channels = image.shape

    # Reshape image into a 2D array of pixels
    pixels = image.reshape(-1, channels)

    print("Compressing...")
    print("Note: This can take a while for large image files.")

    # Train KMeans
    kmeans = KMeans(
        n_clusters=n_colors,
        random_state=42,
        n_init="auto"
    )
    kmeans.fit(pixels)

    print("Almost done.")

    # Replace each pixel with its cluster center
    compressed_pixels = kmeans.cluster_centers_[kmeans.labels_].astype(np.uint8)

    # Reshape back to original image dimensions
    compressed_image = compressed_pixels.reshape(rows, cols, channels)

    # Save compressed image
    output_file = f"{filename.rsplit('.', 1)[0]}-compressed.png"
    io.imsave(output_file, compressed_image)

    print(f"Image has been compressed successfully.")
    print(f"Saved as: {output_file}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python compress.py <image_file>")
        sys.exit(1)

    compress_image(sys.argv[1])