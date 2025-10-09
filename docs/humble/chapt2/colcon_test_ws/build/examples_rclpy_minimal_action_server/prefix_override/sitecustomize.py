import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/awaken/Desktop/ros2_learning/d2l-ros2/docs/humble/chapt2/colcon_test_ws/install/examples_rclpy_minimal_action_server'
