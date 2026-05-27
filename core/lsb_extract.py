import cv2
import random
from core.utils import binary_to_text

def extract_data(image_path, key):
    img = cv2.imread(image_path)

    random.seed(key)
    h, w, _ = img.shape
    total_pixels = h * w

    positions = list(range(total_pixels))
    random.shuffle(positions)

    bits = []

    # 🔥 Extract ALL bits in correct order
    for pos in positions:
        x = pos // w
        y = pos % w

        for channel in range(3):
            bits.append(str(img[x, y, channel] & 1))

    binary_data = ''.join(bits)

    # 🔥 Step 1: Extract header
    header = binary_data[:32]
    data_length = int(header, 2)

    # 🔥 Step 2: Extract exact message
    actual_data = binary_data[32:32 + data_length]

    return binary_to_text(actual_data)