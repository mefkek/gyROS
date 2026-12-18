import tkinter as tk
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class ClickDriverNode(Node):
    def __init__(self):
        super().__init__('click_driver')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)

        self.declare_parameter('target_speed', 0.25)
        self.declare_parameter('window_width', 400)
        self.declare_parameter('window_height', 400)

        self.linear_speed = 0.0
        self.target_speed = self.get_parameter('target_speed').value

        self.width = self.get_parameter('window_width').value
        self.height = self.get_parameter('window_height').value
        self.mid_y = self.height // 2

        self.root = tk.Tk()
        self.root.title('Click to Drive')
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(self.root, width=self.width, height=self.height, bg="black")
        self.canvas.pack()

        # Drawing text and a line
        self.canvas.create_text(
            self.width // 2, self.mid_y - 80,
            text='FORWARD',
            fill="white", 
            font=('Arial', 14, 'bold'), 
            justify='center'
        )
        self.canvas.create_line(
            0, self.mid_y, self.width, self.mid_y,
            fill="white", 
            width=3
        )
        self.canvas.create_text(
            self.width // 2, self.mid_y + 80,
            text='REVERSE',
            fill="white", 
            font=('Arial', 14, 'bold'), 
            justify='center'
        )

        self.canvas.bind('<Button-1>', self.on_left_click)
        self.canvas.bind('<Button-3>', self.stop_robot)
        self.root.bind('<space>', self.stop_robot)
        self.root.protocol('WM_DELETE_WINDOW', self.on_close)

        self.update_loop()

    def on_left_click(self, event):
        if event.y < self.mid_y:
            self.linear_speed = self.target_speed
            status = f'DRIVING FORWARD ({self.linear_speed:.2f} m/s)'
        elif event.y > self.mid_y:
            self.linear_speed = -self.target_speed
            status = f'DRIVING BACKWARD ({self.linear_speed:.2f} m/s)'
        else:
            self.stop_robot()
            return

        self.get_logger().info(status)

    def stop_robot(self, event=None):
        self.linear_speed = 0.0
        self.get_logger().info('STOP')

    def update_loop(self):
        if not rclpy.ok():
            return

        msg = Twist()
        msg.linear.x = float(self.linear_speed)
        self.publisher_.publish(msg)

        rclpy.spin_once(self, timeout_sec=0.0)
        self.root.after(100, self.update_loop)

    def on_close(self):
        self.publisher_.publish(Twist())
        self.root.destroy()

    def run(self):
        self.root.mainloop()


def main(args=None):
    rclpy.init(args=args)
    node = ClickDriverNode()
    try:
        node.run()
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()