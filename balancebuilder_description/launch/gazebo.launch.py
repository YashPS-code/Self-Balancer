import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription,SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    #bridge_config = get_package_share_directory('balancebuilder_description')+ '/config/bridge.yaml'
    pkg_bb_desc = get_package_share_directory('balancebuilder_description')
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')


   # launch GZ Sim with empty world
    SetEnvironmentVariable(
            name="GZ_SIM_RESOURCE_PATH",
            value=pkg_bb_desc
        ),
    
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args' : " -r empty.sdf"
        }.items()          
    )
    
    ros_gz_bridge = Node(
                package="ros_gz_bridge", 
                executable="parameter_bridge",
                )
    
    
   
    # spawn robot with rviz
    robot = IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(pkg_bb_desc, 'launch', 'robot.launch.py')
                )
            )

    return LaunchDescription([
        gz_sim,
        robot,
        ros_gz_bridge,   
    ])