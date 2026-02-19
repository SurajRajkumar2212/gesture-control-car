# ROS 2 Gesture Controlled Robot 🤖✋

This project implements a computer vision-based control system for a ROS 2 robot (TurtleBot3). It uses **Google MediaPipe** to detect hand gestures via a webcam and translates them into velocity commands to drive a robot in a Gazebo simulation.

## 🌟 Features
* **Real-time Gesture Recognition:** Uses MediaPipe and OpenCV to track hand landmarks.
* **ROS 2 Integration:** Completely decoupled architecture with a Perception Node and a Control/Translator Node.
* **Collision Detection:** Uses IMU data to detect crashes and automatically lock the robot to prevent further damage.
* **Simulation Ready:** Includes launch files for both Turtlesim and TurtleBot3 (Gazebo).

## 🛠️ Prerequisites
* **OS:** Ubuntu 22.04 LTS
* **ROS Distro:** ROS 2 Humble Hawksbill
* **Python Dependencies:**
    * `opencv-python`
    * `mediapipe`
    * `numpy`

## 📦 Installation

1.  **Clone the repository into your ROS 2 workspace `src` folder:**
    ```bash
    cd ~/ros2_ws/src
    git clone <YOUR_REPO_URL_HERE>
    ```

2.  **Install dependencies:**
    ```bash
    pip3 install opencv-python mediapipe numpy
    sudo apt install ros-humble-turtlebot3-gazebo
    ```

3.  **Build the package:**
    ```bash
    cd ~/ros2_ws
    colcon build --packages-select gesture_control
    source install/setup.bash
    ```

## 🚀 Usage

### 1. Simulation (Gazebo)
To run the full simulation with the TurtleBot3 and Webcam feed:

```bash
export TURTLEBOT3_MODEL=burger
ros2 launch gesture_control gesture_gazebo_launch.py
