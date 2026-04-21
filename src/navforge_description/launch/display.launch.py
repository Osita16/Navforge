from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():

    urdf_file = os.path.join(
        os.getenv('HOME'),
        'navforge_ws',
        'src',
        'navforge_description',
        'urdf',
        'robot.urdf'
    )

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': open(urdf_file).read()
            }]
        ),
        Node(
            package='rviz2',
            executable='rviz2'
        )
    ])

