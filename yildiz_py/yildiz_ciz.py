import rclpy
import math

from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim.srv import TeleportAbsolute
from std_srvs.srv import Empty


class YildizCiz(Node):

    def __init__(self):
        super().__init__('yildiz_ciz')

        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').value

        self.publisher = self.create_publisher(
            Twist, '/turtle1/cmd_vel', 10)

        self.pose_subscriber = self.create_subscription(
            Pose, '/turtle1/pose', self.pose_callback, 10)

        self.clear_client = self.create_client(
            Empty, '/clear')

        self.teleport_client = self.create_client(
            TeleportAbsolute, '/turtle1/teleport_absolute')

        self.pose = None
        self.state = 'WAIT_SERVICES'
        self.started = False

        self.segment_count = 0
        self.start_x = 0.0
        self.start_y = 0.0
        self.start_theta = 0.0

        self.timer = self.create_timer(0.02, self.control_loop)

        self.get_logger().info('Yildiz cizme node baslatildi.')

    def control_loop(self):

        if self.state == 'WAIT_SERVICES' and not self.started:

            if (self.clear_client.service_is_ready()
                    and self.teleport_client.service_is_ready()):

                self.started = True

                self.get_logger().info('Ekran temizleniyor.')

                future = self.clear_client.call_async(Empty.Request())
                future.add_done_callback(self.clear_done)

        elif self.state == 'MOVE':

            distance = math.sqrt(
                (self.pose.x - self.start_x) ** 2 +
                (self.pose.y - self.start_y) ** 2
            )

            if distance >= self.kenar:
                self.stop()
                self.start_theta = self.pose.theta
                self.state = 'TURN'
            else:
                msg = Twist()
                msg.linear.x = 2.0
                self.publisher.publish(msg)

        elif self.state == 'TURN':

            angle = (self.pose.theta - self.start_theta) % (2 * math.pi)

            if angle >= math.radians(144):
                self.stop()

                self.segment_count += 1

                if self.segment_count >= 5:
                    self.state = 'DONE'
                    self.get_logger().info('Yildiz tamamlandi!')
                else:
                    self.start_x = self.pose.x
                    self.start_y = self.pose.y
                    self.state = 'MOVE'

            else:
                msg = Twist()
                msg.angular.z = 1.5
                self.publisher.publish(msg)

    def clear_done(self, future):

        try:
            future.result()

            self.get_logger().info('Ekran temizlendi.')

            request = TeleportAbsolute.Request()
            request.x = 3.0
            request.y = 3.0
            request.theta = 0.0

            future = self.teleport_client.call_async(request)
            future.add_done_callback(self.teleport_done)

        except Exception as e:
            self.get_logger().error(str(e))

    def teleport_done(self, future):

        try:
            future.result()
            self.state = 'WAIT_POSE'
            self.get_logger().info('Baslangic konumuna gidildi.')

        except Exception as e:
            self.get_logger().error(str(e))

    def pose_callback(self, msg):

        self.pose = msg

        if self.state == 'WAIT_POSE':

            if (abs(msg.x - 3.0) < 0.05
                    and abs(msg.y - 3.0) < 0.05):

                self.start_x = msg.x
                self.start_y = msg.y
                self.state = 'MOVE'

                self.get_logger().info('Yildiz cizimi basliyor.')

    def stop(self):

        msg = Twist()
        self.publisher.publish(msg)


def main(args=None):

    rclpy.init(args=args)

    node = YildizCiz()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.stop()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
