import cv2
from cvzone.HandTrackingModule import HandDetector
import numpy as np
from cvzone.SerialModule import SerialObject

cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)
arduino = SerialObject("COM5")

# Distance thresholds (tweak if needed)
OFF_THRESHOLD = 25     # below this → OFF
MAX_THRESHOLD = 120    # above this → FULL (255)

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)

    if hands:
        hand1 = hands[0]
        lmList1 = hand1["lmList"] # List of 21 landmarks points

        fingers1 = detector.fingersUp(hand1)
        p1 = lmList1[8][:2]  #  Index finger tip
        p2 = lmList1[4][:2]  # Thumb finger tip

        length, info, img = detector.findDistance(p1, p2, img) # with draw
        length = int(length)
        if length:
            if length < OFF_THRESHOLD:
                val = 0
            elif length > MAX_THRESHOLD:
                val = 255
            else:
                val = np.interp(int(length), [0, 255], [OFF_THRESHOLD, MAX_THRESHOLD])
            cv2.putText(img, f"Distance: {length}  Value: {val}", (30, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            arduino.sendData([val])

    cv2.imshow("Image", img)
    cv2.waitKey(1)