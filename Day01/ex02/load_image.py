from PIL import Image, UnidentifiedImageError
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load a JPG/JPEG image, print its shape and return its pixels."""
    try:
        if not isinstance(path, str):
            raise TypeError("path is not a string")
        if not path.lower().endswith((".jpg", ".jpeg")):
            raise ValueError("the image must be a .jpg or .jpeg file")

        # with permet de ferme le fichier automatiquement a la fin
        with Image.open(path) as img:
            arr = np.array(img.convert("RGB"))
        print(f"The shape of image is: {arr.shape}")
    except (TypeError, ValueError, FileNotFoundError,
            UnidentifiedImageError) as e:
        print(f"Error :  {e}")
        return None
    return arr
