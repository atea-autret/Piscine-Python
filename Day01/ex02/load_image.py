from PIL import Image
import numpy as np
#PERSONAL NOTES
# 1 load image => JPG + JPEG
# 2 print format + pixels content

# ERROR
# any error / clear message

def ft_load(path: str) -> array:
 
    # with permet de ferme le fichier automatiquement a la fin
    with Image.open(path).convert("RGB") as img:
        arr = np.array(img)
        print(f"The shape of image is: {arr.shape}") #tuple => (hauteur, largeur, canaux)
        print(img)
