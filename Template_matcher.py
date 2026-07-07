import cv2

def has_scoreboard(frame_path,
                   template_path="template.png",
                   threshold=0.6):

    frame = cv2.imread(frame_path)
    template = cv2.imread(template_path)

    if frame is None or template is None:
        return False

    result = cv2.matchTemplate(
        frame,
        template,
        cv2.TM_CCOEFF_NORMED
    )

    _, max_val, _, _ = cv2.minMaxLoc(result)

    print(f"{frame_path} -> {max_val:.3f}")

    return max_val > threshold