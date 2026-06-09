import cv2
import numpy as np
from PIL import Image, ImageTk

def load_image(path):
    """
    Loads an image from path.
    Returns: Numpy array (RGB).
    """
    # OpenCV loads as BGR, convert to RGB
    img = cv2.imread(path)
    if img is None:
        raise ValueError(f"Could not load image from {path}")
    return cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

def save_image(path, array):
    """
    Saves a numpy array to path.
    Expects RGB array.
    """
    # Convert RGB to BGR for OpenCV
    bgr_img = cv2.cvtColor(array, cv2.COLOR_RGB2BGR)
    cv2.imwrite(path, bgr_img)

def array_to_image_object(array):
    """
    Converts a numpy array to a PIL Image object.
    Helper for resizing or other PIL ops.
    """
    return Image.fromarray(array)

def array_to_photoimage(array, max_size=None):
    """
    Converts numpy array to ImageTk.PhotoImage for display.
    Optional: Resize if max_size (width, height) is provided.
    """
    pil_img = Image.fromarray(array)
    
    if max_size:
        # Resize maintaining aspect ratio
        pil_img.thumbnail(max_size, Image.Resampling.LANCZOS)
        
    return ImageTk.PhotoImage(pil_img)
