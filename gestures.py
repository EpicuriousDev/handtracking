    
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

