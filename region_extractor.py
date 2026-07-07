import cv2
import os
def extract_scoreboard(frame_path):
    os.makedirs("outputs", exist_ok=True)
    img = cv2.imread(frame_path)
    print("Frame shape:", img.shape)
    scoreboard = img[670:830, 180:1750]
    output_path = "outputs/scoreboard.jpg"
    cv2.imwrite(output_path, scoreboard)
    print("Scoreboard extracted")
    return output_path


