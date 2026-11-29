import time
import cv2
import mediapipe as mp
from gestures import finger_states, classify

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
)

connections = [(0,1), (1,2), (2,3), (3,4), (0,5),
               (5,6), (6,7), (7,8), (5,9), (9,10),
               (10,11), (11,12), (9,13), (13,14), (14,15),
               (15,16), (0,17), (17,18), (18,19), (19,20),
               (13,17)]
with HandLandmarker.create_from_options(options) as landmarker:
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    while True:
        ret_state, frame = cap.read()
        if not ret_state:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        ms = int(time.monotonic() * 1000)
        result = landmarker.detect_for_video(img, ms)

        h, w = frame.shape[:2]
        for hand, handedness in zip(result.hand_landmarks, result.handedness):
            pts = [(int(p.x * w), int(p.y * h)) for p in hand]
            finger_tuple = finger_states(hand)
            cv2.putText(frame, str(finger_tuple), (int(hand[0].x * w), int(hand[0].y * h)), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            cv2.putText(frame, f"Count: {sum(finger_tuple)}", (20, 40), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            cv2.putText(frame, f"Identified gesture: {classify(finger_tuple, hand)}", (20, 80), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            for a, b in connections:
                cv2.line(frame, pts[a], pts[b], (0,255,0), 1)
            for point in pts:
                cv2.circle(frame, point, 5, (0, 255, 0), -1)
            x_min = min(x for x, y in pts)
            x_max = max(x for x, y in pts)
            y_min = min(y for x, y in pts)
            y_max = max(y for x, y in pts)
            cv2.rectangle(frame, (x_min - 20, y_min - 20), (x_max + 20, y_max + 20), (0, 255, 0), 2)

        
        cv2.imshow("Hand gestures", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


