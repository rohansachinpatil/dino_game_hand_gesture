import cv2
from cvzone.HandTrackingModule import HandDetector
import pyautogui
import time

# Initialize webcam
cap = cv2.VideoCapture(0)
cap.set(3, 640)  # Width
cap.set(4, 480)  # Height

# Initialize hand detector
detector = HandDetector(detectionCon=0.8, maxHands=1)

# Delay to switch to Chrome window
print("Get ready! Switch to Chrome Dino game in 5 seconds...")
time.sleep(5)

jumped = False

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]  # Landmark list

        # Get Y coordinate of the tip of the index finger (landmark 8)
        y = lmList[8][1]  # y-coordinate of index fingertip

        # Show y-coordinate for debugging (optional)
        cv2.putText(img, f'Y: {y}', (10, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 2)

        # Trigger jump if hand is raised high (adjust 200 as needed)
        if y < 200 and not jumped:
            pyautogui.press("space")
            print("Jump!")
            jumped = True

        elif y >= 200:
            jumped = False  # Reset when hand comes down

    cv2.imshow("Hand Gesture Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
