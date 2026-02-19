import cv2
import csv
import numpy as np
import mediapipe as mp
import os

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
DATA_FILE = 'gesture_data.csv'

GESTURE_MAP = {
    ord('0'): 0, # Neutral (Fist)
    ord('1'): 1, # Move (Index Finger Up)
    ord('2'): 2, # Left Click (Index + Middle Up)
    ord('3'): 3, # Right Click (Index + Middle + Ring Up)
    ord('4'): 4, # Double Click (Four Fingers Up)
    ord('5'): 5, # Stop (Thumb + Index Up)
    ord('6'): 6, # Volume Up (Thumbs Up)
    ord('7'): 7  # Volume Down (Thumbs Down)
}

LABEL_NAMES = {
    0: "Neutral (Fist)",
    1: "Move (Index Up)",
    2: "Left Click (2 Fingers)",
    3: "Right Click (3 Fingers)",
    4: "Dbl Click (4 Fingers)",
    5: "Stop (Thumb+Index)",
    6: "Vol Up (Thumb Up)",
    7: "Vol Down (Thumb Down)"
}

def init_csv():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', newline='') as f:
            writer = csv.writer(f)
            header = ['label']
            for i in range(21):
                header.extend([f'lm{i}_x', f'lm{i}_y'])
            writer.writerow(header)

def save_landmark(label, landmarks):
    data = [label]
    
    base_x, base_y = landmarks[0].x, landmarks[0].y
    
    for lm in landmarks:
        data.append(lm.x - base_x)
        data.append(lm.y - base_y)
        
    with open(DATA_FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(data)

def main():
    init_csv()
    cap = cv2.VideoCapture(0)
    
    print("=== Data Collection Mode ===")
    print("Press keys 0-7 to record corresponding gestures:")
    for k, v in GESTURE_MAP.items():
        print(f"'{chr(k)}': {LABEL_NAMES[v]}")
    print("'q' to Quit")

    counts = {v: 0 for v in LABEL_NAMES}

    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        frame = cv2.flip(frame, 1)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_frame)
        
        display_text = "Press 0-7 to record"
        
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
    
                key = cv2.waitKey(1)
                
                if key in GESTURE_MAP:
                    label = GESTURE_MAP[key]
                    save_landmark(label, hand_landmarks.landmark)
                    counts[label] += 1
                    display_text = f"Recorded: {LABEL_NAMES[label]}"
        
        
        cv2.putText(frame, display_text, (10, 30), cv2.FONT_HERSHEY_PLAIN, 2, (0, 255, 0), 2)
        
        y = 70
        for k in sorted(counts.keys()):
            cv2.putText(frame, f"{LABEL_NAMES[k]}: {counts[k]}", (10, y), cv2.FONT_HERSHEY_PLAIN, 1, (255, 255, 255), 1)
            y += 20

        cv2.imshow('Data Collection', frame)
        
        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
