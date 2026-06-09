import numpy as np

def negative(image):
    """Inverts the colors of the image."""
    return 255 - image

def to_grayscale(image):
    """Converts RGB image to Grayscale (luminance)."""
    if len(image.shape) == 2:
        return image
    
    # ITU-R 601-2 luma transform:
    # L = R * 299/1000 + G * 587/1000 + B * 114/1000
    gray = np.dot(image[...,:3], [0.299, 0.587, 0.114])
    return gray.astype(np.uint8)

def adjust_brightness(image, factor):
    """
    Adjusts brightness.
    Factor > 0: Brighten
    Factor < 0: Darken
    """
    output = image.astype(np.float32) + factor
    return np.clip(output, 0, 255).astype(np.uint8)

def binary_threshold(image, threshold=127):
    """Converts to black and white based on threshold."""
    gray = image
    if len(image.shape) == 3:
        gray = to_grayscale(image)
        
    return ((gray > threshold) * 255).astype(np.uint8)
