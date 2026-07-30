import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
import serial

class SerialBridgeNode(Node):
    def __init__(self):
        super().__init__('serial_bridge_node')
        
        # Connect to the Nano. Change ttyUSB0 to ttyACM0 if necessary.
        try:
            self.ser = serial.Serial('/dev/ttyUSB0', 115200, timeout=1)
            self.get_logger().info("Connected to Arduino Nano")
        except Exception as e:
            self.get_logger().error(f"Failed to connect to Serial: {e}")
            
        self.subscription = self.create_subscription(
            Point,
            'target_coordinates',
            self.listener_callback,
            10)

    def listener_callback(self, msg):
        # Format the coordinates as "X,Y\n" and send them to the Nano
        command = f"{int(msg.x)},{int(msg.y)}\n"
        self.ser.write(command.encode('utf-8'))

def main(args=None):
    rclpy.init(args=args)
    node = SerialBridgeNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()