import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Define the package name
    pkg_gesture_control = get_package_share_directory('gesture_control')

    # Set the path to the TurtleBot3 Gazebo launch file
    # We'll use the 'world' launch file
    turtlebot3_gazebo_launch_file = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'launch',
        'turtlebot3_world.launch.py'
    )

    return LaunchDescription([
        # 1. Launch the TurtleBot3 Gazebo simulation
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(turtlebot3_gazebo_launch_file),
        ),

        # 2. Start your gesture publisher node
        Node(
            package='gesture_control',
            executable='gesture_publisher',
            name='gesture_publisher'
        ),

        # 3. Start your (now modified) translator node
        Node(
            package='gesture_control',
            executable='sim_translator',
            name='sim_translator'
        ),
    ])