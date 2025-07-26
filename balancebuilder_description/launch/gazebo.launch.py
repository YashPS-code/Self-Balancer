import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription,DeclareLaunchArgument,SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    #bridge_config = get_package_share_directory('balancebuilder_description')+ '/config/bridge.yaml'
    pkg_bb_desc = get_package_share_directory('balancebuilder_description')
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')
    world_path = pkg_bb_desc + "/worlds/myworld.sdf"

    # argument for world
    arg_world_sim = DeclareLaunchArgument('world', default_value=world_path, description='world file')

   # launch GZ Sim with empty world
    # SetEnvironmentVariable(
    #         name="GZ_SIM_RESOURCE_PATH",
    #         value= "${pkg_bb_desc}/models"
    #     ),

    os.environ["GZ_SIM_RESOURCE_PATH"] = os.path.join(pkg_bb_desc, "models")
    
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={
            'gz_args' : world_path + " -v 4" #" -r " + world_path + " -v 4"
            #'world': LaunchConfiguration('world')
            #'gz_args' : " -r empty.sdf"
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
    
    #launch republisher
    lidar_republisher = Node(
            package='balancebuilder_description',
            executable='lidar_republish.py',
            name='lidar_republish',
            )
    
    #bridge base_link
    static_tf_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='balancer_to_base_link_tf',
        arguments=['0', '0', '0', '0', '0', '0', 'balancer/base_link', 'base_link']
    )


    return LaunchDescription([
        arg_world_sim, 
        gz_sim,
        robot,
        ros_gz_bridge,
        lidar_republisher,
        static_tf_node,
    ])