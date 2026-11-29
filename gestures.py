import math
def finger_states(hand: list) -> tuple:
    # If distance between thumb tip and pinky knuckle > distance between thumb knuckle and pinky knuckle.
    if dist(hand[4], hand[17]) > dist(hand[2], hand[17]):
        thumb = 1
    else:
        thumb = 0

    # If distance between index tip and wrist > distance between index joint and wrist
    if dist(hand[8], hand[0]) > dist(hand[6], hand[0]):
        index_finger = 1
    else:
        index_finger = 0

    # If distance between middle finger tip and wrist > distance between middle finger joint and wrist
    if dist(hand[12], hand[0]) > dist(hand[10], hand[0]):
        middle_finger = 1
    else:
        middle_finger = 0

    # If distance between ring finger tip and wrist > ring finger joint and wrist
    if dist(hand[16], hand[0]) > dist(hand[14], hand[0]):
        ring_finger = 1
    else:
        ring_finger = 0

    # If distance between pinky finger tip and wrist > pinky finger joint and wrist
    if dist(hand[20], hand[0]) > dist(hand[18], hand[0]):
        pinky_finger = 1
    else:
        pinky_finger = 0

    return (thumb, index_finger, middle_finger, ring_finger, pinky_finger)

gestures = {
        (0, 1, 0, 0, 0): "Raised index finger",
        (0, 0, 1, 0, 0): "Middle finger pointing",
        (0, 0, 0, 0, 1): "Pinky promise",
        (0, 1, 0, 0, 1): "Rock on",
        (1, 1, 0, 0, 1): "Love you",
        (1, 1, 1, 1, 1): "Stop",
        (0, 1, 1, 0, 0): "Victory/Peace",
        (0, 0, 0, 0, 0): "Fist",
        (1, 0, 0, 0, 1): "Call me",
        (1, 1, 0, 0, 0): "L",
        (1, 1, 1, 0, 0): "Pistol",
        (0, 1, 1, 1, 0): "3 Finger Salute"}
def classify(hand_state: tuple, hand) -> str:
    if hand_state == (1, 0, 0, 0, 0):
        th_dir = thumb_direction(hand)
        if th_dir == "sideways":
            return "Thumb sideways"
        elif th_dir == "up":
            return "Thumbs up"
        else:
            return "Thumbs down"

    else:   
        
            if is_ok_sign(hand, hand_state):
                return "Ok sign"
            return gestures.get(hand_state, "No identified gesture.")

def dist(a, b):
    distance = math.hypot((a.x -b.x), (a.y - b.y))
    return distance

def thumb_direction(hand) -> str:
    dx = hand[4].x - hand[2].x
    dy = hand[4].y - hand[2].y
    if abs(dx) > abs(dy):
        return "sideways"
    else:
        if dy < 0:
            return "up"
        else:
            return "down"

def is_ok_sign(hand, states) -> bool:
    gap = dist(hand[4], hand[8])
    size = dist(hand[0], hand[9])
    ratio = gap / size
    if ratio < 0.25 and (states[2:] == (1, 1, 1)):
        return True
    else:
        return False