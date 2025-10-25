import numpy as np
from PIL import Image, ImageEnhance
from pathlib import Path
import cv2

ASCII_CHARS = "@%#*+=-:.  "
# reverse the ASCII_CHARS string
ASCII_CHARS = ASCII_CHARS[::-1]


def resize_image(image, new_width=1000):
    width, height = image.size
    ratio = height / width
    new_height = int(new_width * ratio * 0.46)
    resized_image = image.resize((new_width, new_height))
    return resized_image

def grayify(image):
    grayscale_image = image.convert("L")
    # grayscale_image.save("grayscale_image.png")
    # contraster = ImageEnhance.Contrast(grayscale_image)
    # grayscale_image = contraster.enhance(0.8)
    return grayscale_image

def pixels_to_ascii(image):
    pixels = np.array(image)
    ascii_str = ""
    for row in pixels:
        for pixel in row:
            ascii_str += ASCII_CHARS[int(pixel / 255 * (len(ASCII_CHARS) - 1))]
        ascii_str += "\n"
    return ascii_str

def main():
    path = input("Enter the path to the image file: ")
    try:
        image = Image.open(path)
    except Exception as e:
        print(f"Unable to open image file. {e}")
        return
    new_width = 200
    # get the image feed from the webcam
    # cap = cv2.VideoCapture(0)
    # while True:
    #     ret, frame = cap.read()
    #     if not ret:
    #         print("Failed to capture image from webcam.")
    #         return
    #     cv2.imshow('Webcam', frame)

    #     image = Image.fromarray(frame)

    #     image = resize_image(image, new_width)
    #     image = grayify(image)
    #     ascii_str = pixels_to_ascii(image)
    #      # Press 'q' to exit the loop
    #     output_file = Path("ascii_image.txt")
    #     with open(output_file, "w") as f:
    #         f.write(ascii_str)

    #     if cv2.waitKey(1) == ord('q'):
    #         cap.release()
    #         cv2.destroyAllWindows()
    #         return
    image = resize_image(image, new_width)
    image = grayify(image)
    ascii_str = pixels_to_ascii(image)
    print(ascii_str)
        # Press 'q' to exit the loop
    output_file = Path("ascii_image.txt")
    with open(output_file, "w") as f:
        f.write(ascii_str)

if __name__ == "__main__":
    main()
