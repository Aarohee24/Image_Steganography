import cv2
import random
from core.utils import text_to_binary, add_header

def embed_data(image_path, data, key):
    img = cv2.imread(image_path)

    # 🔥 Convert + add header
    data_bin = text_to_binary(data)
    data_bin = add_header(data_bin)

    random.seed(key)
    h, w, _ = img.shape
    total_pixels = h * w

    positions = list(range(total_pixels))
    random.shuffle(positions)

    idx = 0
    for pos in positions:
        if idx >= len(data_bin):
            break

        x = pos // w
        y = pos % w

        for channel in range(3):
            if idx < len(data_bin):
                pixel = int(img[x, y, channel])
                pixel = (pixel & 254) | int(data_bin[idx])   # 254 = 11111110
                img[x, y, channel] = pixel
                idx += 1

    return img