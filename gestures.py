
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

gestures = {(1, 0, 0, 0, 0): "Thumbs up", 
        (0, 1, 0, 0, 0): "Raised index finger",
        (0, 0, 1, 0, 0): "Middle finger pointing",
        (0, 0, 0, 0, 1): "Pinky promise",
        (0, 1, 0, 0, 1): "Rock on",
        (1, 1, 0, 0, 1): "Love you",
        (1, 1, 1, 1, 1): "Waving",
        (0, 1, 1, 0, 0): "Victory/Peace"}
def classify(hand_state: tuple) -> str:
    return gestures.get(hand_state, "No identified gesture.") 
    