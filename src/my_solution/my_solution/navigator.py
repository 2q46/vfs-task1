import rclpy
from rclpy.node import Node

from std_msgs.msg import Float64MultiArray

class Navigator(Node):

    def __init__(self) -> None:

        super().__init__('navigator')

        self.current_pos = None
        self.target_pos = None

        self.vel_publisher_ = self.create_publisher(Float64MultiArray, "drone_vel", 10)

        self.tgt_pos_subscriber_ = self.create_subscription(Float64MultiArray, "targetpos", self.update_target_pos, 10)
        self.cur_pos_subscriber_ = self.create_subscription(Float64MultiArray, "currentpos", self.update_current_pos, 10)

        period = 0.5
        self.timer_ = self.create_timer(period, self.publish_vel)

    def update_current_pos(self, cur_position : Float64MultiArray) -> None:

        self.cur_position = cur_position.data

    def update_target_pos(self, target_pos : Float64MultiArray) -> None:

        self.target_pos = target_pos.data

    def publish_vel(self):

        vel_vector = Float64MultiArray()
        
        vel_vector.data = [
                float(self.target_pos[0] - self.cur_position[0]),
                float(self.target_pos[1] - self.cur_position[1])
            ]

        self.vel_publisher_.publish(vel_vector)

def main(args=None):

    rclpy.init(args=args)
    navigator = Navigator()
    rclpy.spin(navigator)    
    navigator.destroy_node()
    rclpy.shutdown()