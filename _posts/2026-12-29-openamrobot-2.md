---
layout: post
title: OpenAMRobot 2.0
date: 2026-12-29
description: OpenAMRobot 2.0, open-source mobile manipulator with a lift and two arms
icon: /assets/img/robots/openamrobot-2/icon.jpg
image: /assets/img/robots/openamrobot-2/image.jpg
introduction: OpenAMRobot 2.0 is an open-source mobile manipulator for embodied AI and robotics research. It combines a differential-drive base, a 350 mm lift and two 7-DoF OpenArm 2.0 arms on ROS 2 Jazzy, with a digital twin in Gazebo and MuJoCo.
main-class: 'ground'
color: '#23262B'
tags:
- 'mobile robot'
- 'mobile manipulation'
- 'mobile manipulator'
- 'dual arm'
- '7-dof'
- 'wheeled'
- 'open-source'
- 'research'
- 'education'
- 'ros2'
- 'navigation'
- 'moveit'
- 'embodied ai'
- 'botshare'
twitter_text: Check out OpenAMRobot 2.0
website: https://botshare.ai/openamrobot
wiki_homepage: https://docs.openamrobot.ai
---

OpenAMRobot 2.0 is an open-source mobile manipulator developed by Botshare and the OpenAMRobot community. It is made for teams that work on embodied AI, mobile manipulation and robotics education.

- Base: differential drive with hub motors, 2D LiDAR and depth camera
- Lift: 350 mm travel
- Arms: two OpenArm 2.0 arms with 7 DoF each, optional
- Target computer: NVIDIA Jetson Orin NX
- Licences: MIT (software), CERN-OHL-P-2.0 (hardware), CC BY 4.0 (documentation)

### ROS 2 interface

The software runs on ROS 2 Jazzy with Nav2 for navigation, MoveIt 2 for the arms and ros2_control for the joints. Base, lift and arms share one robot description, so the whole robot can be planned and simulated together.

### Status

Release candidate 2 (December 2026) is software and simulation. You can install the digital twin on Ubuntu 24.04 and run a complete pick mission in Gazebo without a robot. The 2.0 hardware is on pre-order as a DIY kit or assembled, with delivery planned from April 2027.

### Development Resources

- [Documentation](https://docs.openamrobot.ai)
- [Release v2.0.0-rc.2](https://github.com/openAMRobot/openamrobot-release/releases/tag/v2.0.0-rc.2)
- [Installation of the digital twin](https://docs.openamrobot.ai/reference/openamrobot-2/digital-twin/rc2/installation/)
- [Evidence and known limits](https://docs.openamrobot.ai/reference/openamrobot-2/digital-twin/rc2/release/)
- [OpenAMRobot GitHub](https://github.com/openAMRobot)

Manufacturer: [Botshare](https://botshare.ai).
