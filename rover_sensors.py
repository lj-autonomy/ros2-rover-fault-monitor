import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import random

class RoverSensorNode(Node):
    def __init__(self):
        super().__init__('rover_sensors')
        self.publisher_ = self.create_publisher(String, 'rover_telemetry', 10)
        self.timer = self.create_timer(1.0, self.publish_telemetry)
        self.step = 0

    def publish_telemetry(self):
        self.step += 1
        battery = round(random.uniform(22.0, 28.0), 2)
        temp = round(random.uniform(15.0, 48.0), 1)
        msg = String()
        msg.data = f"SOL_412 | STEP:{self.step} | BATT:{battery}V | TEMP:{temp}C"
        self.publisher_.publish(msg)
        self.get_logger().info(f'Broadcasting -> {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = RoverSensorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
