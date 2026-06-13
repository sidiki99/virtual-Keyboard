import cv2
import pyautogui
import math
import time

from hand_tracker import HandTracker
from keyboard import VirtualKeyboard


# =========================
# GLOBAL VARIABLES
# =========================
typed_text = ""
last_click_time = 0
click_active = False


# =========================
# PINCH DETECTION
# =========================
def detect_pinch(lmList):

    if not lmList or len(lmList) < 9:
        return False

    x1, y1 = lmList[4]
    x2, y2 = lmList[8]

    distance = math.hypot(x2 - x1, y2 - y1)

    print("Distance:", int(distance))

    return distance < 80


# =========================
# CAMERA
# =========================
cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)


# =========================
# HAND TRACKER
# =========================
tracker = HandTracker()


# =========================
# KEYBOARD
# =========================
keyboard = VirtualKeyboard()


# =========================
# WINDOW
# =========================
window = "Virtual Keyboard"
cv2.namedWindow(window, cv2.WINDOW_NORMAL)
cv2.resizeWindow(window, 1280, 720)


# =========================
# MAIN LOOP
# =========================
while True:

    success, frame = cap.read()
    if not success:
        break

    frame_h, frame_w = frame.shape[:2]

    # =========================
    # HAND TRACKING
    # =========================
    frame, index_finger, lmList = tracker.find_hands(frame)

    # SAFE CHECK
    if lmList is None:
        lmList = []

    # =========================
    # FIX INDEX MIRROR (ONLY IF NEEDED)
    # =========================
    # if index_finger:
    #     ix, iy = index_finger
    #     index_finger = (frame_w - ix, iy)
    # =========================
    # DRAW KEYBOARD
    # =========================
    frame = keyboard.draw(frame, index_finger)

    # =========================
    # PINCH
    # =========================
    clicked = detect_pinch(lmList)

    # =========================
    # TEXT BOX
    # =========================
    cv2.rectangle(frame, (40, frame_h - 180), (1240, frame_h - 80), (0, 0, 255), -1)

    cv2.putText(
        frame,
        typed_text,
        (60, frame_h - 120),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 255, 255),
        3,
        cv2.LINE_AA
    )

    # =========================
    # CLICK LOGIC
    # =========================
    if index_finger:

        fx, fy = index_finger

        hover_key = None

        for key in keyboard.keys:

            x, y, w, h = key["x"], key["y"], key["w"], key["h"]
            text = key["text"]

            # HOVER DETECTION
            if x < fx < x + w and y < fy < y + h:

                hover_key = text

                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

                # CLICK
                if clicked and not click_active:

                    current_time = time.time()

                    if current_time - last_click_time > 0.4:

                        last_click_time = current_time
                        click_active = True

                        print("Pressed:", text)

                        if text == "SPACE":
                            typed_text += " "
                            pyautogui.press("space")

                        elif text == "BACK":
                            typed_text = typed_text[:-1]
                            pyautogui.press("backspace")

                        else:
                            typed_text += text
                            pyautogui.press(text.lower())

        # DEBUG (optional)
        if hover_key:
            print("HOVERING:", hover_key)

    # =========================
    # RESET CLICK STATE
    # =========================
    if not clicked:
        click_active = False

    cv2.imshow(window, frame)

    if cv2.waitKey(1) & 0xFF in [27, ord("q")]:
        break


cap.release()
cv2.destroyAllWindows()