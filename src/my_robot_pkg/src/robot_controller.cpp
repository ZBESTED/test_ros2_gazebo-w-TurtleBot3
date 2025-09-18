#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

int main(int argc, char * argv[])
{
  rclcpp::init(argc, argv);
  auto node = rclcpp::Node::make_shared("robot_controller");
  RCLCPP_INFO(node->get_logger(), "Robot controller node running!");
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
