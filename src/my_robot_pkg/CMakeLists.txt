cmake_minimum_required(VERSION 3.8)
project(my_robot_pkg)

# ใช้ C++17
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# --- Find dependencies ---
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(visualization_msgs REQUIRED)
find_package(ament_lint_auto REQUIRED)

# --- Executables ---
add_executable(talker src/talker.cpp)
ament_target_dependencies(talker rclcpp std_msgs)

add_executable(listener src/listener.cpp)
ament_target_dependencies(listener rclcpp std_msgs)

add_executable(talker_marker src/talker_marker.cpp)
ament_target_dependencies(talker_marker rclcpp visualization_msgs)

add_executable(robot_controller src/robot_controller.cpp)
ament_target_dependencies(robot_controller rclcpp std_msgs)

# --- Install executables ---
install(TARGETS
  talker
  listener
  talker_marker
  robot_controller
  DESTINATION lib/${PROJECT_NAME}
)

# --- Install launch files ---
install(
  DIRECTORY launch
  DESTINATION share/${PROJECT_NAME}
)

# --- ament_package ต้องอยู่ท้ายสุด ---
ament_package()

# --- Lint testing (optional) ---
if(BUILD_TESTING)
  ament_lint_auto_find_test_dependencies()
endif()
