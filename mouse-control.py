import cv2
import mediapipe as mp
import pyautogui
import math
import time

# screen size
screen_w, screen_h = pyautogui.size()

# mediapipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# webcam
# webcam
cap = cv2.VideoCapture(0)

cap.set(3,640)
cap.set(4,480)

# smoothing variables
prev_x, prev_y = 0, 0
smooth_factor = 8

# click delay
last_click_time = 0
click_delay = 0.5

while True:

    success, img = cap.read()
    img = cv2.flip(img,1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    h, w, c = img.shape

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            # index finger
            x1 = int(handLms.landmark[8].x * w)
            y1 = int(handLms.landmark[8].y * h)

            # middle finger
            x2 = int(handLms.landmark[12].x * w)
            y2 = int(handLms.landmark[12].y * h)

            cv2.circle(img,(x1,y1),10,(255,0,255),cv2.FILLED)
            cv2.circle(img,(x2,y2),10,(255,0,255),cv2.FILLED)

            # convert to screen position
            screen_x = screen_w / w * x1
            screen_y = screen_h / h * y1

            # smoothing
            curr_x = prev_x + (screen_x - prev_x) / smooth_factor
            curr_y = prev_y + (screen_y - prev_y) / smooth_factor

            pyautogui.moveTo(curr_x, curr_y)

            prev_x, prev_y = curr_x, curr_y

            # distance between fingers
            length = math.hypot(x2-x1, y2-y1)

            # click gesture
            if length < 30:

                current_time = time.time()

                if current_time - last_click_time > click_delay:

                    pyautogui.click()
                    last_click_time = current_time

                    cv2.circle(img,(x1,y1),15,(0,255,0),cv2.FILLED)

    cv2.imshow("Hand Mouse Control", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()