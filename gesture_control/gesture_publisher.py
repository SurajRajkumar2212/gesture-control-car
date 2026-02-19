import cv2
import mediapipe as mp
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class GesturePublisher(Node):
    def __init__(self):
        super().__init__('gesture_publisher')
        self.publisher_ = self.create_publisher(String, 'gesture_cmd', 10)
        timer_period = 1.0 / 30.0  # 30Hz
        self.timer = self.create_timer(timer_period, self.timer_callback)

        self.mp_hands = mp.solutions.hands
        self.hands = self.mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
        self.mp_draw = mp.solutions.drawing_utils
        self.cap = cv2.VideoCapture(0)
        self.tip_ids = [4, 8, 12, 16, 20]

        if not self.cap.isOpened():
            self.get_logger().error("Could not open webcam.")
            rclpy.shutdown()

    def get_gesture(self, hand_landmarks):
        landmarks = hand_landmarks.landmark
        finger_status = []
        if landmarks[self.tip_ids[0]].x < landmarks[self.tip_ids[0] - 1].x:
            finger_status.append(1)
        else:
            finger_status.append(0)
        for id in range(1, 5):
            if landmarks[self.tip_ids[id]].y < landmarks[self.tip_ids[id] - 2].y:
                finger_status.append(1)
            else:
                finger_status.append(0)
        fingers_up = sum(finger_status)

        if fingers_up == 0: return "STOP"
        elif fingers_up == 1: return "FORWARD"
        elif fingers_up == 2: return "LEFT"
        elif fingers_up == 3: return "RIGHT"
        elif fingers_up == 5: return "REVERSE"
        else: return ""

    def timer_callback(self):
        success, img = self.cap.read()
        if not success:
            self.get_logger().info("Failed to capture frame.")
            return

        img = cv2.flip(img, 1)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = self.hands.process(img_rgb)

        # Default the command to STOP for this frame
        gesture_command = "STOP"

        # If a hand is detected, try to find a different gesture
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                self.mp_draw.draw_landmarks(img, hand_landmarks, self.mp_hands.HAND_CONNECTIONS)
                recognized_gesture = self.get_gesture(hand_landmarks)
                if recognized_gesture:
                    gesture_command = recognized_gesture # Overwrite STOP if a gesture is found

        # =================================================================
        # CRITICAL CHANGE: This block is now OUTSIDE the 'if' statement.
        # It will run every time, publishing either a recognized
        # gesture or the default "STOP" command.
        msg = String()
        msg.data = gesture_command
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')
        # =================================================================

        cv2.putText(img, gesture_command, (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)
        cv2.imshow("Gesture Control", img)
        cv2.waitKey(1)

def main(args=None):
    rclpy.init(args=args)
    gesture_publisher = GesturePublisher()
    rclpy.spin(gesture_publisher)

    gesture_publisher.cap.release()
    cv2.destroyAllWindows()
    gesture_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()