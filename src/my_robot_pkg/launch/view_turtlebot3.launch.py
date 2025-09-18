# launch/rviz_turtlebot3_launch.py
from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import Command, PathJoinSubstitution
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    # package turtlebot3_description จะถูกติดตั้งแล้วใน ROS2 Humble
    pkg_name = "turtlebot3_description"

    # path ของ URDF
    urdf_file = PathJoinSubstitution(
        [get_package_share_directory(pkg_name), "urdf", "turtlebot3_burger.urdf"]
    )

    # path ของ rviz config
    rviz_config = PathJoinSubstitution(
        [get_package_share_directory(pkg_name), "rviz", "model.rviz"]
    )

    return LaunchDescription([
        # robot_state_publisher
        Node(
            package="robot_state_publisher",
            executable="robot_state_publisher",
            name="robot_state_publisher",
            output="screen",
            parameters=[{"robot_description": Command(["xacro ", urdf_file])}]
        ),

        # joint_state_publisher
        Node(
            package="joint_state_publisher",
            executable="joint_state_publisher",
            name="joint_state_publisher",
            output="screen"
        ),

        # rviz2
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen",
            arguments=["-d", rviz_config]
        )
    ])
