from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def ft_zoom(arr: np.ndarray) -> np.ndarray:
    """Zoom, change the image in gray and display it"""
    height, width = 400, 400
    upper, left = 90, 450
    lower, right = height+upper, width+left
    try:
        if lower > arr.shape[0] or right > arr.shape[1]:
            raise ValueError("the zoom is out of the image")
    except ValueError as e:
        print(f"Error: {e}")
        return None
    arr_crop = arr[upper:lower, left:right]
    img_crop = Image.fromarray(arr_crop).convert("L")
    arr_crop_gray = np.array(img_crop)
    arr_crop_gray = np.expand_dims(arr_crop_gray, axis=2)
    print(f"New shape after slicing: {arr_crop_gray.shape}")
    print(arr_crop_gray)
    plt.imshow(arr_crop_gray, cmap="gray")
    plt.show()
    return arr_crop_gray


def main():
    """Load animal.jpeg, print its pixels, then zoom and display it."""
    try:
        arr = ft_load("animal.jpeg")
        if arr is None:
            return
        print(arr)
        ft_zoom(arr)
    except KeyboardInterrupt:
        print()
    except Exception as e:
        print(f"Error: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
