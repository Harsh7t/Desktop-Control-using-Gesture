import cv2
import pickle
import numpy as np
import mediapipe as mp
from hand_tracking_module import HandDetector
from desktop_controller import DesktopController

cap = cv2.VideoCapture(0)
detector = HandDetector(maxHands=1)
controller = DesktopController()

model = pickle.load(open('./gesture_model.p', 'rb'))

LABELS = {
    0: "Neutral",
    1: "Move",
    2: "Left Click",
    3: "Right Click",
    4: "Double Click",
    5: "Stop",
    6: "Volume Up",
    7: "Volume Down"
}

def get_landmark_features(lm_list):
    return []

def main():
    while True:
        success, img = cap.read()
        if not success:
            break
            
        img = cv2.flip(img, 1)
        h, w, c = img.shape
        
        img = detector.findHands(img)
        lmList = detector.findPosition(img, draw=False)
        
        if lmList and detector.results.multi_hand_landmarks:
            hand_landmarks = detector.results.multi_hand_landmarks[0]
            
            data = []
            process_data = []
            
            base_x = hand_landmarks.landmark[0].x
            base_y = hand_landmarks.landmark[0].y
            
            for lm in hand_landmarks.landmark:
                process_data.append(lm.x - base_x)
                process_data.append(lm.y - base_y)

            prediction = model.predict([process_data])
            gesture_id = int(prediction[0])
            gesture_name = LABELS.get(gesture_id, "Unknown")
            
            if gesture_id == 1:
                x1, y1 = lmList[8][1], lmList[8][2]
                controller.move_mouse(x1, y1, w, h)
                
            elif gesture_id == 2:
                controller.left_click()
                
            elif gesture_id == 3:
                controller.right_click()
                
            elif gesture_id == 4:
                controller.double_click()
                
            elif gesture_id == 5:
                pass 
                
            elif gesture_id == 6:
                controller.volume_up()
                
            elif gesture_id == 7:
                controller.volume_down()

            cv2.putText(img, gesture_name, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                        1, (0, 255, 0), 2, cv2.LINE_AA)

        cv2.imshow("AI Desktop Controller", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
