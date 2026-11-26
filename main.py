import time
import cv2
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.VIDEO,
    num_hands=1,
)

def finger_states(hand: list, handedness: list) -> tuple:
    if handedness[0].category_name == "Right":
        if hand[4].x > hand[3].x:
            thumb: int = 1
        else: 
            thumb: int = 0
    else: 
        if hand[4].x < hand[3].x:
            thumb: int = 1
        else: 
            thumb: int = 0

    if hand[8].y < hand[6].y:
        i_f: int = 1
    else: 
        i_f: int = 0

    if hand[12].y < hand[10].y:
        m_f: int = 1
    else: 
        m_f: int = 0

    if hand[16].y < hand[14].y:
        r_f: int = 1
    else: 
        r_f: int = 0

    if hand[20].y < hand[18].y:
        p_f: int = 1
    else: 
        p_f: int = 0

    return (thumb, i_f, m_f, r_f, p_f)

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
            cv2.putText(frame, str(f"Count: {sum(finger_tuple)}"), (20, 40), cv2.FONT_HERSHEY_COMPLEX, 1, (0, 255, 0), 3)
            
            for point in hand:
                x = int(point.x * w)
                y = int(point.y * h)
                
                cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)
        
        cv2.imshow("Hand gestures", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()
    