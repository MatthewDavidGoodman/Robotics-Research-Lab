# Awesome Robotics — curated resource map

Source: [kiloreux/awesome-robotics](https://github.com/kiloreux/awesome-robotics) (public community-maintained list). Reviewed for inclusion on 2026-12-26.

This is a **selective index**, not a mirror. The source README contains historical/duplicated course links and older software, so each item below is categorized by its practical role. Upstream project links are the canonical destinations where available. Inclusion does not imply current maintenance, production readiness, license compatibility or independent link auditing.

## Courses, theory and textbooks

| Resource | Why it matters | Suggested lab area |
|---|---|---|
| [MIT Underactuated Robotics](https://underactuated.csail.mit.edu/) | Dynamics, optimization and feedback for underactuated systems | [Nonlinear control](../topics/03-nonlinear-dynamics-control/README.md) |
| [Modern Robotics](https://modernrobotics.northwestern.edu/) | Rigid-body transformations, kinematics, dynamics, trajectories and control | [Computational mechanics](../topics/01-computational-mechanics/README.md) |
| [Planning Algorithms — LaValle](https://lavalle.pl/planning/) | Motion planning, configuration spaces and search | [Geometric planning](../topics/04-geometric-planning/README.md) |
| [Probabilistic Robotics](https://mitpress.mit.edu/9780262201629/probabilistic-robotics/) | Localization, mapping, Bayesian filters and uncertainty | [State estimation](../topics/02-state-estimation/README.md) |
| [Robot Academy](https://robotacademy.net.au/) | Practical robotics and computer-vision teaching videos | [Perception](../topics/11-sensor-physics-perception/README.md) |
| [Behavior Trees in Robotics and AI](https://arxiv.org/abs/1709.00084) | Hierarchical task execution and reactive control | [Embodied intelligence](../topics/06-embodied-intelligence/README.md) |

## Software, simulation and implementations

| Resource | Role | Suggested lab area |
|---|---|---|
| [ROS 2](https://docs.ros.org/en/rolling/) | Middleware, nodes, messaging, executors and tooling | [Real-time and embedded systems](../topics/08-real-time-embedded/README.md) |
| [Gazebo](https://gazebosim.org/) | Simulated sensors, robots and environments | [Multiphysics/simulation validation](../topics/12-multiphysics-validation/README.md) |
| [Drake](https://drake.mit.edu/) | Multibody dynamics, optimization, planning and control | [Computational mechanics](../topics/01-computational-mechanics/README.md) |
| [Webots](https://cyberbotics.com/) | Robot and sensor simulation, prototyping | [Multiphysics/simulation validation](../topics/12-multiphysics-validation/README.md) |
| [MRPT](https://www.mrpt.org/) | SLAM, localization, mapping and mobile robotics libraries | [State estimation](../topics/02-state-estimation/README.md) |
| [ViSP](https://visp.inria.fr/) | Visual tracking and visual servoing | [Sensor physics and perception](../topics/11-sensor-physics-perception/README.md) |
| [RBDL](https://github.com/rbdl/rbdl) | Rigid-body dynamics algorithms in C++ | [Computational mechanics](../topics/01-computational-mechanics/README.md) |
| [PythonRobotics](https://github.com/AtsushiSakai/PythonRobotics) | Readable reference implementations of planning, control, filtering and SLAM | [Geometric planning](../topics/04-geometric-planning/README.md) |
| [Unity Robotics Hub](https://github.com/Unity-Technologies/Unity-Robotics-Hub) | Unity/ROS integration examples; evaluate maintenance before use | [Simulation validation](../topics/12-multiphysics-validation/README.md) |

## Research communities and conferences

- [IEEE International Conference on Robotics and Automation (ICRA)](https://www.ieee-ras.org/conferences-workshops/fully-sponsored/icra)
- [IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS)](https://www.iros.org/)
- [Robotics: Science and Systems (RSS)](https://roboticsconference.org/)
- [Conference on Robot Learning (CoRL)](https://www.corl.org/) — complementary current research venue, not originally listed in the source.
- [IEEE Transactions on Robotics](https://www.ieee-ras.org/publications/t-ro)
- [Journal of Field Robotics](https://onlinelibrary.wiley.com/journal/15564967)

## Suggested practical sequence

1. **Model:** implement and test rigid-body transforms, robot forward kinematics and a simple dynamics baseline.
2. **Estimate:** build a Kalman/EKF localization baseline; compare uncertainty consistency with simulated trajectories.
3. **Control:** implement feedback and trajectory tracking in Drake or a small standalone simulator.
4. **Integrate:** connect a simulated robot, sensor streams and diagnostics through ROS 2.
5. **Validate:** compare simulation outputs against analytical invariants, then write reproducible tests and benchmarks.

For production applications, check official documentation, supported releases, hardware requirements and licenses directly. Do not import third-party code into employer projects without approval.
