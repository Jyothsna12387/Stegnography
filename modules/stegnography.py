import cv2
import numpy as np

def hide_character(image_path, char):
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    img = cv2.resize(img, (128, 128))

    ascii_val = ord(char)
    binary = format(ascii_val, '08b')

    flat = img.flatten()

    for i in range(8):
        flat[i] = (flat[i] & 254) | int(binary[i])

    stego = flat.reshape(img.shape)
    cv2.imwrite("images/stego.png", stego)


def retrieve_character():
    img = cv2.imread("images/stego.png", cv2.IMREAD_GRAYSCALE)
    flat = img.flatten()

    binary = ""
    for i in range(8):
        binary += str(flat[i] & 1)

    return chr(int(binary, 2))
