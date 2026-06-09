import numpy as np
import sys
import os

# Add current dir to path
sys.path.append(os.getcwd())

from core.convolution import apply_convolution
from core.kernels import get_box_blur_kernel, get_sharpen_kernel
from core.point_ops import negative

def test_dsp():
    print("Testing DSP Core...")
    
    # Create a random small image 10x10 RGB
    img = np.random.randint(0, 255, (10, 10, 3), dtype=np.uint8)
    
    print("1. Testing Negative...")
    neg = negative(img)
    assert neg.shape == img.shape
    assert neg.dtype == np.uint8
    print("   Negative OK")
    
    print("2. Testing Box Blur Convolution...")
    kernel = get_box_blur_kernel(3)
    blurred = apply_convolution(img, kernel)
    assert blurred.shape == img.shape
    assert blurred.dtype == np.uint8
    print("   Blur OK")
    
    print("3. Testing Sharpen Convolution...")
    sharpen_kernel = get_sharpen_kernel()
    sharp = apply_convolution(img, sharpen_kernel)
    assert sharp.shape == img.shape
    print("   Sharpen OK")
    
    print("DSP Core Verification Successful!")

if __name__ == "__main__":
    test_dsp()
