import time
from PIL import Image
import numpy as np
import os
import cv2

ASCII_CHARS = "@%#*+=-:.  "
ASCII_CHARS = ASCII_CHARS[: :-1]

def resize_and_gray(image:Image, new_width = 200):
    width, height = image.size
    ratio = height / width
    new_height  = int(new_width * ratio * 0.46) # 0.46 acomodates for the font aspect ratio
    resized_image = image.resize((new_width, new_height))
    gray_image = resized_image.convert("L")
    return gray_image

def pixel_to_ascii(image:Image):
    image  = np.array(image)
    ascii_str = ""
    for row in image:
        for pixel in row:
            ascii_str += ASCII_CHARS[int(pixel/255 * (len(ASCII_CHARS)))- 1]
        ascii_str += "\n"
    return ascii_str


def main():
    # capture video
    filename="videos/dog.mp4"
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: couldn't open camera.")
        exit()

    fps = cap.get(cv2.CAP_PROP_FPS)
    duration = 1/fps
    # loop through each frame
    while True:
        ret, frame = cap.read()

        #check the end of video
        if not ret:
            print("End of video")
            break
        
        image = Image.fromarray(frame)

        # display the frame
        # cv2.imshow('video frame', frame)

        # press 'q' to quit
        # if cv2.waitKey(10) == ord('q'):
        #     break

        # resize and convert  to grayscale according to terminal size
        resized_image = resize_and_gray(image)

        # convert each pixel to corresponding ascii character
        ascii_text = pixel_to_ascii(resized_image)
        if os.name == 'nt':
            _ = os.system('cls')  # For Windows
        else:
            _ = os.system('clear') # For Linux/macOS
        print(ascii_text)
        time.sleep(duration)

        # write the frame ascii to .txt file
        # frame_num = int(cap.get(cv2.CAP_PROP_POS_FRAMES))

        # folder = filename.split('/')[1].split('.')[0]
        # os.makedirs(folder, exist_ok=True)
        # file_name = f"{folder}/ascii_text_{frame_num}.txt"
        # with open(file_name, 'w') as f:
        #     f.write(ascii_text)

if __name__ =="__main__":
    main()