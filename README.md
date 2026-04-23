# 🚀 Navforge

### *A Modular ROS2 Autonomous Navigation Stack*

---

## 🧭 Overview

**Navforge** is a ground-up implementation of a complete **autonomous navigation pipeline in ROS2**, integrating:

* 🗺️ **SLAM Toolbox** → real-time mapping
* 📍 **AMCL** → probabilistic localization
* 🧭 **Nav2** → planning, control & behavior execution

The goal is not just to run Nav2—but to **understand and build the full stack layer-by-layer**.

---

## 🏗️ System Architecture

```
                +----------------------+
                |      SLAM Toolbox    |
                |   (Mapping Phase)    |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |         Map          |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |        AMCL          |
                |   (Localization)     |
                +----------+-----------+
                           |
                           v
                +----------------------+
                |         Nav2         |
                |  Planner + Controller|
                +----------+-----------+
                           |
                           v
                +----------------------+
                |        Robot         |
                +----------------------+
```

---

## ⚙️ Tech Stack

* **ROS2 Humble**
* **Nav2 (Navigation2 Stack)**
* **SLAM Toolbox**
* **AMCL**
* **RViz2 + Gazebo**
* **URDF / TF2**

---

## 📁 Project Structure

```
Navforge/
├── navforge_description/   # Robot model (URDF, TF tree)
├── navforge_bringup/       # Launch files (simulation + navigation)
├── navforge_navigation/    # Nav2 configs & parameters
├── maps/                   # Saved maps
├── config/                 # AMCL, costmaps, planners
└── worlds/                 # Simulation environments
```

---

## 🔄 Workflow

### 🗺️ 1. Mapping (SLAM)

* Run SLAM Toolbox
* Generate occupancy grid map
* Save map (`.yaml + .pgm`)

---

### 📍 2. Localization (AMCL)

* Load saved map
* Use particle filter for pose estimation
* Publish `map → odom` transform

---

### 🧭 3. Navigation (Nav2)

* Global planner → path generation
* Local controller → motion execution
* Recovery behaviors → robustness

---

## 🎯 Features

* ✅ End-to-end navigation pipeline
* ✅ Modular architecture (plug-and-play components)
* ✅ Real-time mapping and localization
* 🚧 Custom planner/controller (planned)
* 🚧 Dynamic obstacle handling

---

## ▶️ How to Run

### 1️⃣ Build Workspace

```bash
colcon build
source install/setup.bash
```

### 2️⃣ Launch Simulation

```bash
ros2 launch navforge_description display.launch.py
```

### 3️⃣ Run SLAM

```bash
ros2 launch slam_toolbox online_async_launch.py
```

### 4️⃣ Run Navigation

```bash
ros2 launch nav2_bringup navigation_launch.py use_sim_time:=True
```

---

## 🧠 Key Concepts Implemented

* TF Tree (`map → odom → base_link`)
* Costmaps (global + local)
* Behavior Trees (Nav2)
* Path Planning & Control
* Sensor fusion (Lidar + odometry)

---

## 💥 Challenges Faced

* ROS2 package structure & build issues
* Launch file installation (setup pitfalls)
* TF inconsistencies
* Nav2 parameter tuning

---

## 🌱 Philosophy

> “Don’t just use Nav2.
> Build it, break it, understand it.”

---

## 🚀 Future Work

* 🔥 Custom global planner
* 🔥 Multi-robot navigation
* 🔥 Real hardware deployment
* 🔥 AI-based obstacle prediction

---

## 👤 Author

**Osita Bharti**
Mechatronics & Robotics Enthusiast

---

## ⭐ Navforge

A project built not from perfection—
but from persistence.

---
