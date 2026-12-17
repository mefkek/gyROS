from launch import LaunchDescription
from launch.actions import Shutdown
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='gyros_control',
            executable='click_driver',
            name='click_driver',
            output='screen',
            # Closing this node will close other ones
            on_exit=Shutdown(),
        ),
        Node(
            package='gyros_display',
            executable='odom_plt',
            name='odom_plt',
            output='screen',
            # parameters=[{'example': 1.0}],
        ),
    ])