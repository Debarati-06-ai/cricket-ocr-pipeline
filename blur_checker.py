import cv2
def is_blurry(image_path):
    img = cv2.imread(image_path, 0)
    variance = cv2.Laplacian(img,cv2.CV_64F).var()
    print("Blur Score:", variance)
    if variance < 100:
        return True
    return False

  
