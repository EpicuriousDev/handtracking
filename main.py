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
            finger_tuple = finger_states(hand, handedness)
            cv2.putText(frame, str(finger_tuple), (int(hand[0].x * w), int(hand[0].y * h)), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            cv2.putText(frame, f"Count: {sum(finger_tuple)}", (20, 40), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            cv2.putText(frame, f"Identified gesture: {classify(finger_tuple)}", (20, 80), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            for point in hand:
                x = int(point.x * w)
                y = int(point.y * h)
                
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
        
        cv2.imshow("Hand gestures", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


