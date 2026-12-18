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
            parameters=[
                {'target_speed': 0.3},
                {'window_width': 400},
                {'window_height': 400},
            ]
        ),
        Node(
            package='gyros_display',
            executable='odom_plt',
            name='odom_plt',
            output='screen',
            parameters=[
                {'max_points': 512},
                {'odom_queue_depth': 10},
                {'display_fps': 30},
                {'source_topic': '/odom'},
            ],
        ),
    ])