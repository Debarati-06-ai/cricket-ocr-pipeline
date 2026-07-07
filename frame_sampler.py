import cv2
import os
def extract_frames(video_path):
    print("Opening Video:",video_path)
    os.makedirs("frames", exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("Error : Video could not be opened")
        return
    count = 0
    saved = 0
    saved_frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if count % 30 == 0:
            frame_path = f"frames/frame_{count}.jpg"
            success = cv2.imwrite(frame_path, frame)
            saved_frames.append(frame_path)
            print("Saving:", frame_path, "Success:", success)
            saved += 1
        count += 1
    cap.release()
    print("Total frames saved:", saved)
    return saved_frames

