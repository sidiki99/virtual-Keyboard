import cv2
import mediapipe as mp


class HandTracker:

    def __init__(self):

        self.mp_hands = mp.solutions.hands

        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.85,
            min_tracking_confidence=0.85
        )

        self.mp_draw = mp.solutions.drawing_utils

    # =========================
    # FIND HANDS
    # =========================
    def find_hands(self, frame):

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        results = self.hands.process(rgb)

        index_finger = None

        lmList = []

        if results.multi_hand_landmarks:

            for handLms in results.multi_hand_landmarks:

                h, w, c = frame.shape

                for id, lm in enumerate(handLms.landmark):

                    cx = int(lm.x * w)

                    cy = int(lm.y * h)

                    lmList.append((cx, cy))

                    # INDEX FINGER TIP
                    if id == 8:
                        index_finger = (cx, cy)

                # DRAW HAND
                self.mp_draw.draw_landmarks(
                    frame,
                    handLms,
                    self.mp_hands.HAND_CONNECTIONS
                )

        return frame, index_finger, lmList