# ROS 2 Time Publisher Assignment

This ROS 2 package (`my_assignment_pkg`) demonstrates a **simple publisher–subscriber system** in ROS 2 Humble on Ubuntu 22.04 LTS. It is designed for educational purposes and can be used as a template for assignments or practice projects.

---

## 📂 Package Structure

my_assignment_pkg/
├── package.xml # Package metadata
├── setup.py # Python build/setup info
├── my_assignment_pkg/
│ ├── init.py
│ ├── talker.py # Publisher node
│ └── listener.py # Subscriber node
└── README.md

---

## 🧰 Nodes Description

### 1. `talker.py` – Time Publisher
- Publishes the **current system time** to the topic `current_time` every second.
- Uses `std_msgs/String` message type.
- Example output:
[INFO] [time_publisher]: Published time: 14:30:01
[INFO] [time_publisher]: Published time: 14:30:02

### 2. `listener.py` – Time Subscriber
- Subscribes to the `current_time` topic.
- Prints received time messages.
- Example output:
[INFO] [time_listener]: Received time: 14:30:01
[INFO] [time_listener]: Received time: 14:30:02

---

## ⚡ Dependencies

- ROS 2 Humble
- Ubuntu 22.04 LTS
- Python 3
- `colcon` build tools
- Standard ROS 2 message package: `std_msgs`

---

## 🏗️ Build and Run Instructions

### 1. Build Workspace
cd ~/ros2_ws
source /opt/ros/humble/setup.bash
colcon build
source install/setup.bash

### 2. Run Publisher
ros2 run my_assignment_pkg talker

### 3. Run Subscriber (in a new terminal)
ros2 run my_assignment_pkg listener

Both terminals should show the publisher sending timestamps and the subscriber receiving them.

Ensure the ROS 2 environment is sourced in every new terminal:
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash

You can modify the publisher timer to change the frequency of messages.
This package can be used as a template for other ROS 2 publisher-subscriber assignments.

📦 GitHub Repository

The full package is pushed to GitHub:
Repository URL: https://github.com/AJAY-M-S/Ros_timepublisher

📝 Author

Ajay M S
ROS 2 Humble Assignment

