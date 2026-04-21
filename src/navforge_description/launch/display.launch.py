from launch import LaunchDescription
from launch_ros.actions import Node
import os

def generate_launch_description():

    # Path to URDF file
    urdf_file = os.path.join(
        os.getenv('HOME'),
        'navforge_ws',
        'src',
        'navforge_description',
        'urdf',
        'robot.urdf'
    )

    return LaunchDescription([

        # Publish robot state (TF + URDF)
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': open(urdf_file).read()
            }]
        ),

        # RViz
        Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen'
        )
    ])
