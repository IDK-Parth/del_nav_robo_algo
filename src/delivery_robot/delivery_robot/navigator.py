import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class Navigator(Node):

    def __init__(self):
        super().__init__('navigator')

        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(1.0, self.move)

    def move(self):
        msg = Twist()
        msg.linear.x = 0.2
        msg.angular.z = 0.1
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = Navigator()
    rclpy.spin(node)
    rclpy.shutdown()