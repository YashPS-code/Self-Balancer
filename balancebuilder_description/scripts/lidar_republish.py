#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

class LidarFrameFixer(Node):
    def __init__(self):
        super().__init__('lidar_frame_fixer')
        self.pub = self.create_publisher(LaserScan, '/scan_fixed', 10)
        self.sub = self.create_subscription(LaserScan, '/scan', self.callback, 10)

    def callback(self, msg):
        msg.header.frame_id = 'lidar_link'
        self.pub.publish(msg)

if __name__ == '__main__':
    rclpy.init()
    node = LidarFrameFixer()
    rclpy.spin(node)
    rclpy.shutdown()