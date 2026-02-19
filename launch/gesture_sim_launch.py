from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Start the Turtlesim simulator
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='sim'
        ),
        # Start your gesture publisher node
        Node(
            package='gesture_control',
            executable='gesture_publisher',
            name='gesture_publisher'
        ),
        # Start your new translator node
        Node(
            package='gesture_control',
            executable='sim_translator',
            name='sim_translator'
        ),
    ])