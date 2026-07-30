#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class MyNode(Node):

    def __init__(self):
        super().__init__("first_node")
        self.counter_ = 0 
        self.create_timer(1.0, self.timer_callback)  # Logs a timestamped INFO message to the terminal, the /rosout network topic, and local log files it is a better way of saying print()

    def timer_callback(self):
        self.get_logger().info("Hello" + str(self.counter_))
        self.counter_ += 1



def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
           

    rclpy.shutdown()

if __name__ == '__main__':
    main() 