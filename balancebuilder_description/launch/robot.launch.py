import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')
    pkg_bb_description = get_package_share_directory('balancebuilder_description')
    bridge_config=get_package_share_directory('balancebuilder_description')+ '/config/bridge.yaml'

    rviz_config_file = os.path.join(pkg_bb_description, 'config', 'slam.rviz')

    # Argument to enable sim time
    arg_use_sim_time = DeclareLaunchArgument(
        'use_sim_time',
        default_value='true',
        description="Enable sim time from /clock"
    )
    
    #robot state publisher
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name = 'robot_state_publisher',
        parameters=[{
            'use_sim_time': use_sim_time,
            'robot_description': ParameterValue(
                Command(['xacro ', os.path.join(pkg_bb_description, 'urdf/balancebuilder.xacro')]),
                value_type= str,
            )
        }]
    )

    ros_gz_bridge = Node(
                package="ros_gz_bridge", 
                executable="parameter_bridge",
                #arguments=["/scan@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan"],
                parameters = [
                    {'config_file': bridge_config}],
                )

    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            "-topic", "/robot_description",
            "-name", "balancer",
            "-allow_renaming", "true",
            "-z", "1.0",
            "-x", "0.0",
            "-y", "0.0",
            "-Y", "0.0",
        ],
        output = 'screen',
        parameters=[{
            use_sim_time: True,
        }]
    )

    # RViz node
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    return LaunchDescription([
        arg_use_sim_time,
        robot_state_publisher_node,
        spawn_robot,
        rviz_node,
        ros_gz_bridge,
    ])