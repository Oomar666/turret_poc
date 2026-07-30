# 2-DOF Turret Proof of Concept (ROS 2)

A ROS 2 package that implements a 2-Degree-of-Freedom (Pan/Tilt) automated tracking turret. The system utilizes computer vision to detect and track a specific target (a purple disk pad) and actuates servos via a serial bridge to keep a laser pointer aimed at the target's center. 

## System Architecture

The project is split into two primary ROS 2 nodes:
*   **`vision_node`**: Captures webcam video, converts frames to the HSV color space, and isolates the target using color masking and contour detection via OpenCV. It calculates the centroid of the largest matching contour and publishes the X and Y coordinates to the `/target_coordinates` topic.
*   **`serial_bridge_node`**: Subscribes to `/target_coordinates`, parses the data, and sends it over a USB serial connection to an Arduino microcontroller.

## Hardware Stack
*   **Compute:** Ubuntu (running ROS 2)
*   **Microcontroller:** Arduino Nano
*   **Actuators:** 2x Micro Servos (Pan & Tilt configuration)
*   **Sensors:** Standard USB Webcam
*   **Payload:** Laser pointer module

## Software & Dependencies
*   ROS 2 (Tested on Ubuntu)
*   Python 3.x
*   OpenCV (`cv2`)
*   `rclpy`
*   `geometry_msgs`
*   Arduino IDE (for microcontroller firmware)

## Safety & Mechanical Limits
To prevent hardware collisions and damage to the mounting brackets, strict mechanical limits are enforced at the microcontroller level. The camera resolution (640x480) is mapped to safe servo angles via the Arduino firmware:
*   **Pan Range:** 60° to 140°
*   **Tilt Range:** 90° to 150°

## Build Instructions
Clone this repository into the `src` directory of your ROS 2 workspace:
```bash
cd ~/ros2_ws/src
git clone [https://github.com/Oomar666/turret_poc.git](https://github.com/Oomar666/turret_poc.git)
cd ~/ros2_ws
colcon build --packages-select turret_poc
source install/setup.bash

