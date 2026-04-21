import cv2
import mediapipe as mp
import pyautogui
import math
import numpy as np

# Disable pyautogui delay and failsafe for real-time, smooth responsiveness
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = False

# Get actual screen dimensions
screen_width, screen_height = pyautogui.size()

# Webcam Setup
cam = cv2.VideoCapture(0)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

cam_width = 640
cam_height = 480

# Mediapipe Setup
mp_hands = mp.solutions.hands
# Using max_num_hands=1 for performance and focus
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# -- 1. VIRTUAL ACTIVE BOX (Pointer Speed) --
# This dictates pointer speed. A smaller box means you have to move your fingers
# less to cover the entire screen.
box_margin_x = 100 # Distance from left/right
box_margin_y = 120 # Distance from top/bottom
# The active area inside the camera will be roughly 440x240 pixels.

# -- 2. EXPONENTIAL SMOOTHING --
alpha = 0.4 # Factor: High (e.g. 0.8) = fast/jittery, Low (e.g. 0.2) = slow/smooth
prev_mouse_x, prev_mouse_y = 0, 0
curr_mouse_x, curr_mouse_y = 0, 0

# Click State
click_threshold = 40 # Pixel distance between index and thumb to trigger click
clicking = False

print(f"Screen Size: {screen_width}x{screen_height}")
print("Starting Virtual Mouse... Press 'ESC' or 'q' in the camera window to exit.")

while True:
    ret, frame = cam.read()
    if not ret:
        print("Failed to grab frame.")
        break
        
    # Flip the frame for a mirror effect (more natural feeling)
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Draw Active Box so the user sees where they have to keep their hand
    cv2.rectangle(frame, (box_margin_x, box_margin_y), 
                  (cam_width - box_margin_x, cam_height - box_margin_y), 
                  (255, 0, 255), 2)
    
    result = hands.process(rgb_frame)
    
    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            landmarks = hand_landmarks.landmark
            
            # --- Index Finger Tip (Landmark 8) ---
            index_x = int(landmarks[8].x * cam_width)
            index_y = int(landmarks[8].y * cam_height)
            
            # --- Thumb Tip (Landmark 4) ---
            thumb_x = int(landmarks[4].x * cam_width)
            thumb_y = int(landmarks[4].y * cam_height)
            
            # Draw circles on pointer and thumb
            cv2.circle(frame, (index_x, index_y), 10, (0, 255, 255), cv2.FILLED)
            cv2.circle(frame, (thumb_x, thumb_y), 10, (255, 0, 255), cv2.FILLED)
            
            # Distance between thumb and index for clicking
            distance = math.hypot(index_x - thumb_x, index_y - thumb_y)
            
            # -- 3. JITTER-FREE CLICKING LOGIC --
            if distance < click_threshold:
                # Pre-Click / Clicking State
                # We do NOT move the mouse when fingers are pinched.
                # This perfectly eliminates the slip/jitter right before clicking.
                if not clicking:
                    cv2.circle(frame, (index_x, index_y), 15, (0, 255, 0), cv2.FILLED)
                    print("Left Click!")
                    pyautogui.click()
                    clicking = True
            else:
                clicking = False
                
                # We only map and move when NOT clicking (Pointer Mode)
                # Ensure the interpolation matches the bounds of our Active Box
                x_mapped = np.interp(index_x, (box_margin_x, cam_width - box_margin_x), (0, screen_width))
                y_mapped = np.interp(index_y, (box_margin_y, cam_height - box_margin_y), (0, screen_height))
                
                # Apply Exponential Moving Average Smoothing
                curr_mouse_x = prev_mouse_x * (1 - alpha) + x_mapped * alpha
                curr_mouse_y = prev_mouse_y * (1 - alpha) + y_mapped * alpha
                
                # Move the mouse
                pyautogui.moveTo(curr_mouse_x, curr_mouse_y)
                
                # Update previous coordinates
                prev_mouse_x, prev_mouse_y = curr_mouse_x, curr_mouse_y
                
    cv2.imshow("Hand Tracking - Virtual Mouse", frame)
    
    key = cv2.waitKey(1)
    if key == 27 or key == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
