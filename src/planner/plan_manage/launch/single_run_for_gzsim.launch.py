import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
from launch.substitutions import PythonExpression
from launch.conditions import IfCondition, UnlessCondition

import launch_ros.actions
import launch_ros.descriptions

def generate_launch_description():
    #LaunchConfiguration
    
    rviz_config_path = os.path.join(get_package_share_directory('ego_planner'), 'launch', 'gazebo.rviz')

    obj_num = LaunchConfiguration('obj_num', default=10)
    drone_id = LaunchConfiguration('drone_id', default=0)
    inflation_radius = LaunchConfiguration('inflation_radius', default=0.3)
    grid_map_pose_type = LaunchConfiguration('grid_map_pose_type', default=3)  # 1: PoseStamped, 2: Odometry, 3: TF

    map_size_x = LaunchConfiguration('map_size_x', default = 50.0)
    map_size_y = LaunchConfiguration('map_size_y', default = 50.0)
    map_size_z = LaunchConfiguration('map_size_z', default = 5.0)
    odom_topic = LaunchConfiguration('odom_topic', default = 'odom')
    fixed_frame_id = LaunchConfiguration('fixed_frame_id', default = 'odom')

    # # 声明全局参数
    # obj_num_cmd = DeclareLaunchArgument('obj_num', default_value=obj_num, description='Number of objects')
    # drone_id_cmd = DeclareLaunchArgument('drone_id', default_value=drone_id, description='Drone ID')
    
    # map_size_x_cmd = DeclareLaunchArgument('map_size_x', default_value=map_size_x, description='Map size along x')
    # map_size_y_cmd = DeclareLaunchArgument('map_size_y', default_value=map_size_y, description='Map size along y')
    # map_size_z_cmd = DeclareLaunchArgument('map_size_z', default_value=map_size_z, description='Map size along z')
    # odom_topic_cmd = DeclareLaunchArgument('odom_topic', default_value=odom_topic, description='Odometry topic')
    
    # Include advanced parameters
    advanced_param_include = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(
            get_package_share_directory('ego_planner'), 'launch', 'advanced_param.launch.py')),
        launch_arguments={
            'drone_id': drone_id,
            'fixed_frame_id': fixed_frame_id,
            'inflation_radius': inflation_radius,
            'grid_map_pose_type': grid_map_pose_type,

            'map_size_x_': map_size_x,
            'map_size_y_': map_size_y,
            'map_size_z_': map_size_z,
            'odometry_topic': odom_topic,
            'obj_num_set': obj_num,
            
            'camera_pose_topic': 'pose',
            'depth_topic': 'depth_image',
            'cloud_topic': 'cloud_wo',
            
            'cx': str(320.0),
            'cy': str(240.0),
            'fx': str(432.496042035043),
            'fy': str(432.496042035043),
            'max_vel': str(1.0),
            'max_acc': str(1.0),
            'max_jrk': str(0.01),
            'planning_horizon': str(7.5),
            'use_distinctive_trajs': 'True',
            'flight_type': str(2),
            'point_num': str(4),
            'point0_x': str(15.0),
            'point0_y': str(0.0),
            'point0_z': str(1.0),
            
            'point1_x': str(-15.0),
            'point1_y': str(0.0),
            'point1_z': str(1.0),
            
            'point2_x': str(15.0),
            'point2_y': str(0.0),
            'point2_z': str(1.0),
            
            'point3_x': str(-15.0),
            'point3_y': str(0.0),
            'point3_z': str(1.0),
            
            'point4_x': str(15.0),
            'point4_y': str(0.0),
            'point4_z': str(1.0),
        }.items()
    )
    
    # Trajectory server node
    traj_server_node = Node(
        package='ego_planner',
        executable='traj_server',
        name=['drone_', drone_id, '_traj_server'],
        output='screen',
        remappings=[
            ('position_cmd', ['drone_', drone_id, '_planning/pos_cmd']),
            ('planning/bspline', ['drone_', drone_id, '_planning/bspline'])
        ],
        parameters=[
            {'traj_server/time_forward': 1.0},
            {'traj_server/fixed_frame_id': fixed_frame_id}
        ]
    )

    # RViz node
    rviz_node = launch_ros.actions.Node(
            package='rviz2', executable='rviz2', output='screen',
            arguments=['--display-config', rviz_config_path])
    
    ld = LaunchDescription()
        
    # ld.add_action(map_size_x_cmd)
    # ld.add_action(map_size_y_cmd)
    # ld.add_action(map_size_z_cmd)
    # ld.add_action(odom_topic_cmd)
    # ld.add_action(obj_num_cmd)
    # ld.add_action(drone_id_cmd)

    # 添加 Map Generator 节点
    ld.add_action(advanced_param_include)
    ld.add_action(traj_server_node)
    ld.add_action(rviz_node)

    return ld