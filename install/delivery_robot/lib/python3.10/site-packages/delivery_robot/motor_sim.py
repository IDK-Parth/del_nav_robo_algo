import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class MotorSim(Node):

    def __init__(self):
        super().__init__('motor_sim')

        self.sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.callback,
            10
        )

    def callback(self, msg):
        self.get_logger().info(
            f"Moving -> Linear: {msg.linear.x:.2f}, Angular: {msg.angular.z:.2f}"
        )


def main():
    rclpy.init()
    node = MotorSim()
    rclpy.spin(node)
    rclpy.shutdown()