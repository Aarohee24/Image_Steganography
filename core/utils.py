def text_to_binary(text):
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary_data):
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    return ''.join(chr(int(char, 2)) for char in chars)


# 🔥 Add message length header (IMPORTANT)
def add_header(data):
    length = len(data)
    header = format(length, '032b')  # 32-bit header
    return header + data


def extract_header(binary_data):
    length = int(binary_data[:32], 2)
    actual_data = binary_data[32:32 + length]
    return actual_data