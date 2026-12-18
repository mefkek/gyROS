import time
import rclpy
import threading
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation
from nav_msgs.msg import Odometry
from collections import deque
from rclpy.node import Node

"""
To launch:

ros2 run gyros_display odom_plt
"""

class OdomPlt(Node):
    def __init__(self):
        super().__init__('odom_plt')

        self.get_logger().info('Initializing OdomPlt')

        self.declare_parameter('max_points', 512)
        self.declare_parameter('odom_queue_depth', 10)
        self.declare_parameter('display_fps', 30)
        self.declare_parameter('source_topic', '/odom')

        self.max_points = self.get_parameter('max_points').value
        self.odom_queue_depth = self.get_parameter('odom_queue_depth').value
        self.disp_interval = 1/self.get_parameter('display_fps').value
        self.source = self.get_parameter('source_topic').value

        self.tims = deque(maxlen=self.max_points)
        self.px = deque(maxlen=self.max_points)
        self.py = deque(maxlen=self.max_points)
        self.dx = deque(maxlen=self.max_points)
        self.dy = deque(maxlen=self.max_points)

        self.start_tim = time.monotonic()

        self.odom = self.create_subscription(
            Odometry,
            self.source,
            self.odom_callback,
            self.odom_queue_depth
        )

        self.get_logger().info(
            f'Listening to \'{self.source}\''
        )

    def odom_callback(self, msg):
        self.tims.append(time.monotonic() - self.start_tim)
        self.px.append(msg.pose.pose.position.x)
        self.py.append(msg.pose.pose.position.y)
        self.dx.append(msg.twist.twist.linear.x)
        self.dy.append(msg.twist.twist.linear.y)

    def plt(self):
        fig, axes = plt.subplots(2, 1, sharex=True)
        ax_pos, ax_vel = axes

        x_plt, = ax_pos.plot([], [], label='X')
        y_plt, = ax_pos.plot([], [], label='Y')

        dx_plt, = ax_vel.plot([], [], label='X')
        dy_plt, = ax_vel.plot([], [], label='Y')

        fig.suptitle('gyROS Display: Odom Monitor')
        ax_pos.set_ylabel('Position [m]')
        axes[-1].set_xlabel('Time [s]')
        ax_vel.set_ylabel('Velocity [m/s]')

        for ax in axes:
            ax.grid(True)
            ax.legend()

        def update_plt(frame):
            t = list(self.tims)

            if not t: return

            x = list(self.px)
            y = list(self.py)

            dx = list(self.dx)
            dy = list(self.dy)

            x_plt.set_data(t, x)
            y_plt.set_data(t, y)

            dx_plt.set_data(t, dx)
            dy_plt.set_data(t, dy)

            for ax in axes:
                ax.set_xlim(max(0, t[-1] - 10), max(10, t[-1]))
                ax.relim()
                ax.autoscale_view(scalex=False, scaley=True)

        ani = FuncAnimation(
            fig,
            update_plt,
            interval=self.disp_interval,
            cache_frame_data=False
        )
        plt.show()

        return ani

def main(args=None):
    rclpy.init(args=args)
    n = OdomPlt()

    ros_thread = threading.Thread(
        target=rclpy.spin,
        args=(n,),
        daemon=True
    )
    ros_thread.start()

    try:
        n.plt()
    finally:
        n.destroy_node()
        rclpy.shutdown()
        ros_thread.join(timeout=1)
