import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class FaultMonitorNode(Node):
    def __init__(self):
        super().__init__('fault_monitor')
        self.subscription = self.create_subscription(String, 'rover_telemetry', self.listener_callback, 10)
        self.cmd_pub = self.create_publisher(String, 'rover_command', 10)

    def listener_callback(self, msg):
        parts = msg.data.split('|')
        battery = float(parts[2].split(':')[1].replace('V', ''))
        temp = float(parts[3].split(':')[1].replace('C', ''))

        if battery < 23.5 or temp > 42.0:
            status = "ALERT?: SAFE_MODE_TRIGGERED"
            self.get_logger().warn(f'{status} | Batt: {battery}V, Temp: {temp}C')
        else:
            status = "NOMINAL"
            self.get_logger().info(f'Status: {status} | Batt: {battery}V, Temp: {temp}C')

        cmd = String()
        cmd.data = status
        self.cmd_pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = FaultMonitorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
