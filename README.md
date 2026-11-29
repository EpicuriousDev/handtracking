# Hand gestures

Real-time hand gesture recognition from your webcam, in Python.


## Gestures
| Gesture | How to replicate the gesture |
|---|---|
| Raised index finger | Index up |
| Middle finger pointing | Middle finger up |
| Pinky promise | Pinky up |
| Rock on | Index and pinky up |
| Love you | Thumb, index and pinky up |
| Victory/Peace | Index and middle up |
| L | Thumb and index up |
| Pistol | Thumb, index and middle up |
| 3 Finger Salute | Index, middle and ring up |
| Call me | Thumb and pinky up |
| Stop | All five up |
| Fist | All folded |
| Thumbs up / down / sideways | Only the thumb out, pointing up, down or sideways |
| Ok sign | Thumb and index tips touching, the other three up |

## How it works
1. **Hand landmarks.** Each webcam frame is mirrored and passed to Google's pretrained MediaPipe Hand Landmarker, which returns 21 points per hand (wrist, knuckles, joints and fingertips) as x/y values between 0 and 1.
2. **Finger states.** For each finger, the code checks whether the tip is further from the wrist than the middle joint is. If so, the finger counts as up (1), otherwise folded (0). The thumb folds sideways, so it's checked against the pinky knuckle instead. Because this uses distances rather than "is the tip higher on screen", it keeps working when the hand is turned sideways or shows its back.
3. **Special gestures.** Some gestures share a finger pattern, so they get an extra check first:
   - **Thumbs up/down/sideways:** the direction the thumb points, from its base to its tip. A mostly horizontal direction means sideways; otherwise up or down.
   - **Ok sign:** the gap between the thumb and index tips, divided by the size of the hand (wrist to middle knuckle). Dividing by the hand size means the check works both close to the camera and far away.
4. **Classification.** Every other pattern is looked up in a dictionary of finger tuples, such as `(0, 1, 1, 0, 0)` → Victory/Peace. Unknown patterns show "No identified gesture."
5. **Drawing.** The 21 points are drawn as a skeleton, with a box around the hand and the finger states, count and gesture name on screen.

## Install
Requires Python
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
curl.exe -L -o hand_landmarker.task https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/resolve/main/hand_landmarker.task
```

## Usage
```
python main.py
```
Press `q` to quit.

## Limitations
Gesture identification isn't perfect, might turn it into a ML model in the future to learn more about ML. This also only works with `1` hand.

## Credits
Hand landmark model: [MediaPipe](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker) by Google (Apache 2.0).
Claude helped with the project idea, the setup boilerplate(as a CBL project), hints and code review. The gesture logic is my own.