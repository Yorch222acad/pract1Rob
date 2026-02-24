import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32

import random

class MinimalSubscriber(Node): 

    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            Float32,
            'dist',
            self.listener_callback,
            10)
        self.subscription 

    def listener_callback(self, msg):
        if msg.data <= 5:
            self.get_logger().info('Alert!! I heard: "%s"' % msg.data)
        


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    rclpy.spin(minimal_subscriber)

    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()