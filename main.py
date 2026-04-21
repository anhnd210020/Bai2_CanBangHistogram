import cv2
import os

input_folder = "input"
output_folder = "output"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

files = ["face.png", "mountain.png"]

for file_name in files:
    path = os.path.join(input_folder, file_name)
    img = cv2.imread(path)

    if img is None:
        print("Cannot open", file_name)
        continue

    name = file_name.split(".")[0]

    # RGB/BGR processing
    b, g, r = cv2.split(img)
    b = cv2.equalizeHist(b)
    g = cv2.equalizeHist(g)
    r = cv2.equalizeHist(r)
    img_bgr = cv2.merge((b, g, r))

    # HSV processing
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    hsv[:, :, 2] = cv2.equalizeHist(hsv[:, :, 2])
    img_hsv = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    cv2.imwrite(os.path.join(output_folder, name + "_original.png"), img)
    cv2.imwrite(os.path.join(output_folder, name + "_bgr.png"), img_bgr)
    cv2.imwrite(os.path.join(output_folder, name + "_hsv.png"), img_hsv)

    print(file_name, "processed successfully")