import cv2


class VirtualKeyboard:

    def __init__(self):

        self.keys = []

        # KEYBOARD POSITION
        self.start_x =100
        self.start_y = 200

        # BIGGER KEYS
        self.key_w = 70
        self.key_h = 70

        self.spacing = 15

        self.create_keys()

        # self.start_x = 150
        # self.start_y = 250

        # self.key_w = 70
        # self.key_h = 70

        # self.spacing = 10

    # =========================
    # CREATE KEYS
    # =========================
    def create_keys(self):

        rows = [
            "QWERTYUIOP",
            "ASDFGHJKL",
            "ZXCVBNM"
        ]

        for i, row in enumerate(rows):

            for j, key in enumerate(row):

                x = self.start_x + j * (self.key_w + self.spacing)

                y = self.start_y + i * (self.key_h + self.spacing)

                self.keys.append({
                    "text": key,
                    "x": x,
                    "y": y,
                    "w": self.key_w,
                    "h": self.key_h
                })

        # SPACE
        self.keys.append({
            "text": "SPACE",
            "x": self.start_x,
            "y": self.start_y + 3 * (self.key_h + self.spacing),
            "w": self.key_w * 5,
            "h": self.key_h
        })

        # BACKSPACE
        self.keys.append({
            "text": "BACK",
            "x": self.start_x + 6 * (self.key_w + self.spacing),
            "y": self.start_y + 3 * (self.key_h + self.spacing),
            "w": self.key_w * 3,
            "h": self.key_h
        })

    # =========================
    # DRAW KEYBOARD
    # =========================
    def draw(self, frame, index_finger=None):

        for key in self.keys:

            x = key["x"]
            y = key["y"]
            w = key["w"]
            h = key["h"]

            # DEFAULT COLOR
            color = (200, 200, 200)

            # HOVER EFFECT
            if index_finger:

                fx, fy = index_finger

                print("Finger:", fx, fy)

                if x < fx < x + w and y < fy < y + h:
                     color = (0, 255, 255)
                     print("HOVERING:", key["text"])

            # DRAW KEY
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                color,
                3
            )

            text = key["text"]

            # TEXT CENTER
            text_size = cv2.getTextSize(
                text,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                2
            )[0]

            tx = x + (w - text_size[0]) // 2

            ty = y + (h + text_size[1]) // 2

            # DRAW TEXT
            cv2.putText(
                frame,
                text,
                (tx, ty),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

        return frame