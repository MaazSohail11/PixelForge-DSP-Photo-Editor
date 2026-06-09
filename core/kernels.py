import numpy as np

def get_box_blur_kernel(size=3):
    """Returns a normalized box blur kernel."""
    return np.ones((size, size)) / (size * size)

def get_gaussian_kernel(size=3, sigma=1.0):
    """Generates a Gaussian kernel."""
    ax = np.linspace(-(size - 1) / 2., (size - 1) / 2., size)
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-0.5 * (np.square(xx) + np.square(yy)) / np.square(sigma))
    return kernel / np.sum(kernel)

def get_sharpen_kernel(intensity=1.0):
    """
    Returns a sharpening kernel with adjustable intensity.
    intensity: 0.0 to 1.0+ (0 = no effect, 1 = standard sharpen)
    """
    center = 1 + 4 * intensity
    edge = -intensity
    return np.array([
        [0, edge, 0],
        [edge, center, edge],
        [0, edge, 0]
    ])

def get_edge_detection_kernel(intensity=1.0):
    """
    Returns an edge detection kernel with adjustable intensity.
    intensity: 0.0 to 1.0+ (0 = no effect, 1 = standard edge detect)
    """
    center = 1 + 8 * intensity
    edge = -intensity
    return np.array([
        [edge, edge, edge],
        [edge, center, edge],
        [edge, edge, edge]
    ])

