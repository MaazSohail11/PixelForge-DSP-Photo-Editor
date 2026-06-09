import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

def convolve_2d(image, kernel):
    """
    Applies a 2D convolution using a kernel over a single-channel image.
    
    Args:
        image: 2D numpy array (H, W)
        kernel: 2D numpy array (k, k) - must be square and odd-sized usually
    
    Returns:
        Convolved 2D numpy array
    """
    kernel_h, kernel_w = kernel.shape
    pad_h = kernel_h // 2
    pad_w = kernel_w // 2
    
    # Pad the image with reflection to handle edges
    padded_image = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode='reflect')
    
    # Create windows
    # shape: (H, W, kh, kw)
    windows = sliding_window_view(padded_image, (kernel_h, kernel_w))
    
    # Multiply elements and sum (convolution)
    # We perform element-wise multiplication of each window with the kernel, then sum
    output = np.sum(windows * kernel, axis=(2, 3))
    
    return output

def apply_convolution(image, kernel):
    """
    Applies convolution to a generic image (grayscale or RGB).
    
    Args:
        image: numpy array (H, W) or (H, W, 3)
        kernel: numpy array (k, k)
        
    Returns:
        Filtered image as uint8
    """
    image = image.astype(np.float32)
    output = np.zeros_like(image)
    
    # If RGB
    if len(image.shape) == 3:
        for c in range(3):
            output[:, :, c] = convolve_2d(image[:, :, c], kernel)
    else:
        output = convolve_2d(image, kernel)
        
    # Clip results to valid range
    output = np.clip(output, 0, 255).astype(np.uint8)
    return output
