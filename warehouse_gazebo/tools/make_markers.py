import os

import cv2

OUT_DIR = 'models/box/materials/textures'

dictionary = cv2.aruco.Dictionary_get(cv2.aruco.DICT_5X5_100)

for marker_id in range(54):
    image = cv2.aruco.drawMarker(dictionary, marker_id, 400)
    path = os.path.join(OUT_DIR, f'marker_{marker_id:02d}.png')
    image = cv2.copyMakeBorder(image, 60, 60, 60, 60, cv2.BORDER_CONSTANT, value=255)
    cv2.imwrite(path, image)
