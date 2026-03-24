import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class FakeLidar(Node):

    def __init__(self):
        super().__init__('fake_lidar')
        self.pub = self.create_publisher(LaserScan, '/scan', 10)
        self.timer = self.create_timer(0.5, self.publish_scan)

    def publish_scan(self):
        msg = LaserScan()
        msg.header.frame_id = "laser"
        msg.angle_min = -1.57
        msg.angle_max = 1.57
        msg.angle_increment = 0.01
        msg.range_min = 0.2
        msg.range_max = 10.0

        num = int((msg.angle_max - msg.angle_min) / msg.angle_increment)
        msg.ranges = [2.0] * num

        self.pub.publish(msg)


def main():
    rclpy.init()
    node = FakeLidar()
    rclpy.spin(node)
    rclpy.shutdown()