import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from datetime import datetime

class TimePublisher(Node):
    def __init__(self):
        super().__init__('time_publisher')
        self.publisher_ = self.create_publisher(String, 'current_time', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)
        self.get_logger().info('⏰ Time Publisher Node has started.')

    def timer_callback(self):
        now = datetime.now().strftime("%H:%M:%S")
        msg = String()
        msg.data = f'Current system time: {now}'
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published time: {now}')

def main(args=None):
    rclpy.init(args=args)
    node = TimePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
