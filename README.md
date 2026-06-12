# Robot Path Planning Simulator

## Overview

Robot Path Planning Simulator is a Python-based project that demonstrates autonomous robot navigation in a 2D grid environment using the A* (A-Star) Search Algorithm.

The simulator calculates the shortest collision-free path from a start position to a goal position while avoiding obstacles. This project helps in understanding fundamental robotics concepts such as path planning, obstacle avoidance, graph search, and heuristic-based navigation.

---

## Features

* Grid-Based Environment Simulation
* Obstacle Detection and Avoidance
* A* Path Planning Algorithm
* Shortest Path Calculation
* Path Visualization in Console
* Start and Goal Position Configuration
* Heuristic-Based Search

---

## Technologies Used

* Python 3
* Heap Queue (Priority Queue)
* Graph Search Algorithms
* Heuristic Functions
* Object-Oriented Programming Concepts

---

## Algorithm Used

### A* (A-Star) Search Algorithm

A* is one of the most widely used path-planning algorithms in robotics and autonomous systems.

It combines:

* Actual Cost (g)
* Heuristic Cost (h)

to calculate:

f(n) = g(n) + h(n)

where:

* g(n) = distance from start node
* h(n) = estimated distance to goal node
* f(n) = total estimated cost

The algorithm always expands the node with the lowest estimated total cost.

---

## Project Structure

robot-path-planning-simulator/

├── robot_path_planner.py

├── README.md

└── screenshots/

```
├── output1.png

├── output2.png

└── output3.png
```

---

## Sample Environment

Legend:

S = Start Position

G = Goal Position

█ = Obstacle

* = Planned Path

. = Free Space

Example:

S . . . . . . . . .

. █ █ █ . . . █ █ .

. . . █ . . . █ . .

. █ . █ . █ . █ . .

. █ . . . █ . . . .

. █ █ █ . █ █ █ █ .

. . . . . . . . █ .

. █ █ █ █ █ █ . █ .

. . . . . . . . . .

. █ █ █ █ █ █ █ . G

---

## Output

The simulator displays:

* Path Found Status
* Path Coordinates
* Path Length
* Visual Representation of the Planned Route

---

## Learning Outcomes

This project helped in understanding:

* Robot Navigation
* Autonomous Path Planning
* Search Algorithms
* Heuristic Functions
* Graph Traversal Techniques
* Obstacle Avoidance Strategies
* Priority Queue Implementation

---

## Applications

* Autonomous Mobile Robots
* Warehouse Robots
* Delivery Robots
* Drone Navigation
* Self-Driving Vehicles
* Industrial Automation

---

## Future Improvements

* Dijkstra Algorithm Implementation
* Breadth First Search (BFS)
* Depth First Search (DFS)
* Dynamic Obstacle Avoidance
* Graphical User Interface (Tkinter/Pygame)
* Real-Time Robot Simulation
* ROS Integration
* Multi-Robot Navigation

---

## How to Run

1. Clone the repository

git clone https://github.com/your-username/robot-path-planning-simulator.git

2. Navigate to the project folder

cd robot-path-planning-simulator

3. Run the program

python robot_path_planner.py

---

## Author

Shloka Togarllu

Computer Engineering Student | Robotics and AI Enthusiast
