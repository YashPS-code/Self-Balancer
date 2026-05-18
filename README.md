# 🤖 Self-Balancing Robot

A simulation and control project for a two-wheeled self-balancing robot using **ROS2**, **Gazebo**, and **RViz**. This project demonstrates closed-loop control, sensor fusion, and real-time visualization in a robotics simulation environment.

---

## ▶️ Demo
<a href="https://drive.google.com/file/d/16hqHr0lq02g-G_3mGTZA69VS0LsE4FIj/view?usp=sharing"> Play Balancer </a>

---

## 🚀 Features

* 🧠 PID-based self-balancing controller
* 🛞 Differential drive robot model
* 🌐 ROS2 node-based modular architecture
* 🧪 Physics-based simulation in Gazebo
* 📊 Real-time visualization in RViz
* 📡 IMU + encoder-based feedback system

---

## 📦 Packages

* `balancebuilder_description` – URDF/Xacro robot model
* `balancebuilder_pid` – PID controller and control nodes
* `balancebuilder_nav` – SLAM

---

## ⚙️ Requirements

* ROS2 (Humble)
* Gazebo (Harmonic or compatible)
* RViz2
* Python 3.8+

---

## 🔧 Installation

```bash
# Create workspace
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws/src

# Clone repository
git clone https://github.com/YashPS-code/Self-Balancer.git

# Build
cd ~/ros2_ws
colcon build

# Source
source install/setup.bash
```

---

## ▶️ Running the Simulation

### 1. Launch Gazebo and Rviz

```bash
ros2 launch balancebuilder_description gazebo.launch.py
```

### 2. Launch Controller

```bash
ros2 run balancebuilder_pid pid.py
```

---

## 🎮 Control Logic

The robot maintains balance using a **PID controller**:

* **Input:** Tilt angle (from IMU)
* **Output:** Motor velocity

Control law:

```
u(t) = Kp * e(t) + Ki * ∫e(t)dt + Kd * de(t)/dt
```

Where:

* `e(t)` = desired angle (0°) - current tilt

---

## 📁 Project Structure

```
.
├── balancebuilder_description/
├── balancebuilder_pid/
├── balancebuilder_nav/
└── README.md
```

---

## 📌 Future Improvements

* 🔁 Sensor fusion (Kalman Filter)
* 🎯 Path planning
* 🤖 Real hardware deployment
