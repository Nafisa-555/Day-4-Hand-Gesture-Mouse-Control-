# Hand Gesture Mouse Control 🖱️

This project is a Computer Vision application that allows users to control the mouse cursor using hand gestures.

Using a webcam, the system tracks hand landmarks and converts finger movements into mouse actions.

## Features

- Real-time hand tracking
- Move mouse cursor using index finger
- Click mouse using finger gesture
- Smooth cursor movement
- Webcam-based interaction

## Technologies Used

- Python
- OpenCV
- MediaPipe
- PyAutoGUI

## How It Works

The webcam captures live video using OpenCV.  
MediaPipe detects hand landmarks and tracks finger positions.

The index finger position is mapped to the screen coordinates to move the mouse cursor.

When the index finger and middle finger come close together, a mouse click is triggered.


## Controls
### Gesture - Action 

1. Index finger move - Move cursor 
2. Index + middle finger close - Click 
3. Press Q - Exit program 


## Author

Nafisa Ansari

