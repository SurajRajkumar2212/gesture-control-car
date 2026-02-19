import rclpy
import numpy as np
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist
from sensor_msgs.msg import Imu

class SimTranslator(Node):
    def __init__(self):
        super().__init__('sim_translator')

        # Subscribes to the gesture command
        self.subscription = self.create_subscription(
            String,
            'gesture_cmd',
            self.gesture_callback,
            10)

        # Subscribes to the IMU for collision detection
        self.imu_subscription = self.create_subscription(
            Imu,
            '/imu',
            self.imu_callback,
            10)

        # Publishes velocity commands to the robot
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)

        # State variable to lock movement after a crash
        self.collision_detected = False
        # Threshold for detecting a collision (in m/s^2)
        self.collision_threshold = 20.0 

        self.get_logger().info('Simulation Translator Node has started with collision detection.')

    def imu_callback(self, msg):
        # Calculate the magnitude of the linear acceleration vector
        accel = msg.linear_acceleration
        magnitude = np.sqrt(accel.x**2 + accel.y**2 + accel.z**2)

        # If magnitude exceeds threshold and we haven't already crashed, flag a collision
        if magnitude > self.collision_threshold and not self.collision_detected:
            self.collision_detected = True
            self.get_logger().warn(f'Collision Detected! Acceleration: {magnitude:.2f} m/s^2. Robot locked.')
            # Immediately publish a stop command
            self.publisher_.publish(Twist())


    def gesture_callback(self, msg):
        command = msg.data
        twist_msg = Twist()

        # The "STOP" gesture now also serves as a reset after a collision
        if command == "STOP":
            if self.collision_detected:
                self.get_logger().info('Collision state reset by user. Regaining control.')
                self.collision_detected = False
            # No need to set Twist values, they are already zero for STOP

        # If a collision has occurred, ignore all other movement commands
        if self.collision_detected:
            self.get_logger().warn('Robot is in a collision-locked state. Show STOP gesture to reset.')
            self.publisher_.publish(Twist()) # Continuously send stop commands
            return

        # --- NEW, SLOWER SPEEDS ---
        if command == "FORWARD":
            twist_msg.linear.x = 0.25  # Reduced from 2.0
        elif command == "REVERSE":
            twist_msg.linear.x = -0.25 # Reduced from -2.0
        elif command == "LEFT":
            twist_msg.angular.z = 0.7  # Reduced from 2.0
        elif command == "RIGHT":
            twist_msg.angular.z = -0.7 # Reduced from -2.0

        # Publish the translated Twist message
        self.publisher_.publish(twist_msg)

def main(args=None):
    rclpy.init(args=args)
    sim_translator = SimTranslator()
    rclpy.spin(sim_translator)
    sim_translator.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()