#!/usr/bin/env python3

import rclpy
import math
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import Twist
from tf_transformations import euler_from_quaternion

class Pid_control(Node):
    def __init__(self):
        super().__init__('bb_bot')

        self.set_theta = 0.0
        self.theta_Kp, self.theta_Ki, self.theta_Kd = 1.6, 0.24, 0.16
        self.curr_theta, self.prev_tilt_err, self.tilt_err_sum = 0.0, 0.0, 0.0

        self.create_subscription(Imu, '/imu/data', self.imu_callback, 1)

        self.publisher = self.create_publisher(Twist, '/cmd_vel', 1)

        self.velocity = Twist()

        #x--> forward
        self.velocity.linear.x, self.velocity.linear.y = 0.0, 0.0
        self.velocity.linear.z, self.velocity.angular.x = 0.0, 0.0
        self.velocity.angular.y, self.velocity.angular.z = 0.0, 0.0

    def controller(self, *ls):
        Kp, Ki, Kd, curr_value, set_value, prev_err, err_sum = ls

        curr_err = curr_value - set_value  #proportional

        err_change = curr_err - prev_err    #differential

        err_sum += curr_err #integral

        p = Kp*curr_err
        i = Ki*err_sum
        d = Kd*err_change

        pid = p + i + d
        prev_err = curr_err

        return prev_err, err_sum, pid

    def display(self, *msg):
        # Quaternion Position
        print("---------Quaternion (in radians)---------")
        print("x = %.5f, y = %.5f, z = %.5f, w = %.5f" % (msg[0], msg[1], msg[2], msg[3]))

        # Euler Angles
        print("-------roll pitch yaw (in radians)-------")
        print("r = %.5f p = %.5f, y = %.5f" % ( self.curr_theta, msg[4], msg[5]))
        print("-------roll pitch yaw (in degrees)-------")
        print("r = %.5f, p = %.5f, y = %.5f" % (math.degrees(self.curr_theta),
                                                math.degrees(msg[4]), math.degrees(msg[5])))
        # tilt_pid Values
        print("-----------------P I D (theta) -------------------")
        print("Previous Error = %f" % self.prev_tilt_err)
        print("Error Sum = %f" % self.tilt_err_sum)
        print("tilt PID = %f" % msg[6])
        print("Wheel Velocity = %f" % self.velocity.linear.x)
        print("----------------------------------------\n")

    def imu_callback(self, msg):
        orientation_list = [ msg.orientation.x, msg.orientation.y, msg.orientation.z, msg.orientation.w]

        # Converting Quaternion to euler angles
        self.curr_theta, p, self.curr_yaw = euler_from_quaternion(orientation_list)

        # Tilt controller
        tilt_pid_ls = [self.theta_Kp, self.theta_Ki, self.theta_Kd, self.curr_theta,
                       self.set_theta, self.prev_tilt_err, self.tilt_err_sum]
        self.prev_tilt_err, self.tilt_err_sum, tilt_pid = self.controller(*tilt_pid_ls)

        # wheel velocity publisher
        self.velocity.linear.x = tilt_pid
        self.velocity.angular.z = 0.0
        
        self.publisher.publish(self.velocity)

        msg_values = orientation_list + [p, self.curr_yaw, tilt_pid]
        self.display(*msg_values)

def main():
    # Initializing ROS2
    rclpy.init()
    try:
        # Instantiation of the class SelfBalancingBot
        self_balancer = Pid_control()
        # Spin forever
        rclpy.spin(self_balancer)
    except KeyboardInterrupt:
        # Destroy the Node
        self_balancer.destroy_node()

if __name__ == '__main__':
    main()
