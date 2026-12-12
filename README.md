Autonomous Mars Rover Fault Protection System (ROS 2)

A multi-node ROS 2 Python autonomy architecture simulating onboard spacecraft telemetry streaming, real-time anomaly detection, and autonomous SAFE_MODE fault recovery.

Engineering Motivation

In deep-space planetary exploration (such as Mars rover operations), communication latency between Earth and the spacecraft prevents real-time human intervention during hardware anomalies. Onboard flight software must continuously monitor power and thermal telemetry and autonomously transition subsystems into a protective state before damage occurs.

System Architecture

• rover_sensors (Publisher Node): Simulates onboard Command & Data Handling (C&DH) hardware interfaces, publishing live battery voltage (V) and internal thermal readings (°C) at 1 Hz to the /rover_telemetry topic.
• fault_monitor (Subscriber / Publisher Node): Subscribes to /rover_telemetry, parses incoming sensor packets, evaluates safety thresholds (Battery < 23.5V or Temp > 42.0°C), and publishes NOMINAL or SAFE_MODE_TRIGGERED state commands to /rover_command.

Tech Stack

• Framework: ROS 2 Jazzy (rclpy, std_msgs)
• Language: Python 3
• Environment: Docker / Linux (ament_python build system)

How to Run

bash
# Build the workspace
cd ~/ros2_ws
colcon build
source install/setup.bash

# Terminal 1: Start onboard sensor telemetry
ros2 run rover_autonomy rover_sensors

# Terminal 2: Start autonomous fault monitor
ros2 run rover_autonomy fault_monitor
Use code with caution.
