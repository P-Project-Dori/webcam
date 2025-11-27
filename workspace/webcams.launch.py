#!/usr/bin/env python3

from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration


def generate_launch_description():
    # Launch arguments
    webcam1_device = LaunchConfiguration('webcam1_device', default='/dev/camera-webcam1')
    webcam2_device = LaunchConfiguration('webcam2_device', default='/dev/camera-webcam2')
    webcam3_device = LaunchConfiguration('webcam3_device', default='/dev/camera-webcam3')
    image_width = LaunchConfiguration('image_width', default='640')
    image_height = LaunchConfiguration('image_height', default='360')
    framerate = LaunchConfiguration('framerate', default='10.0')
    pixel_format = LaunchConfiguration('pixel_format', default='yuyv')
    brightness = LaunchConfiguration('brightness', default='150')
    contrast = LaunchConfiguration('contrast', default='150')
    saturation = LaunchConfiguration('saturation', default='150')

    return LaunchDescription([
        # Launch arguments
        DeclareLaunchArgument(
            'webcam1_device',
            default_value='/dev/camera-webcam1',
            description='Device path for webcam 1'
        ),
        DeclareLaunchArgument(
            'webcam2_device',
            default_value='/dev/camera-webcam2',
            description='Device path for webcam 2'
        ),
        DeclareLaunchArgument(
            'webcam3_device',
            default_value='/dev/camera-webcam3',
            description='Device path for webcam 3'
        ),
        DeclareLaunchArgument(
            'image_width',
            default_value='640',
            description='Image width for both cameras'
        ),
        DeclareLaunchArgument(
            'image_height',
            default_value='360',
            description='Image height for both cameras'
        ),
        DeclareLaunchArgument(
            'framerate',
            default_value='10.0',
            description='Framerate for both cameras'
        ),
        DeclareLaunchArgument(
            'pixel_format',
            default_value='yuyv',
            description='Pixel format for both cameras'
        ),
        DeclareLaunchArgument(
            'brightness',
            default_value='150',
            description='Brightness value (0-255, default: 150)'
        ),
        DeclareLaunchArgument(
            'contrast',
            default_value='150',
            description='Contrast value (0-255, default: 150)'
        ),
        DeclareLaunchArgument(
            'saturation',
            default_value='150',
            description='Saturation value (0-255, default: 150)'
        ),

        # USB Camera 1
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam_node_camera1',
            namespace='camera1',
            parameters=[{
                'video_device': webcam1_device,
                'image_width': image_width,
                'image_height': image_height,
                'framerate': framerate,
                'pixel_format': pixel_format,
                'brightness': brightness,
                'contrast': contrast,
                'saturation': saturation,
            }],
            output='screen',
            respawn=True,
            respawn_delay=2.0
        ),

        # USB Camera 2
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam_node_camera2',
            namespace='camera2',
            parameters=[{
                'video_device': webcam2_device,
                'image_width': image_width,
                'image_height': image_height,
                'framerate': framerate,
                'pixel_format': pixel_format,
                'brightness': brightness,
                'contrast': contrast,
                'saturation': saturation,
            }],
            output='screen',
            respawn=True,
            respawn_delay=2.0
        ),

        # USB Camera 3
        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam_node_camera3',
            namespace='camera3',
            parameters=[{
                'video_device': webcam3_device,
                'image_width': image_width,
                'image_height': image_height,
                'framerate': framerate,
                'pixel_format': pixel_format,
                'brightness': brightness,
                'contrast': contrast,
                'saturation': saturation,
            }],
            output='screen',
            respawn=True,
            respawn_delay=2.0
        ),
    ])
