This project is a quiet demonstration of how to breathe life into a robot from a URDF (Unified Robot Description Format) file within a physics simulation, and how to gently guide its joints to a target position.

📖 Contents
✨ Core Concepts

📂 The Two Elements

🔧 Preparation

🚀 Awakening the Simulation

⚙️ The Flow of the Simulation

💡 Finding Your Own Path

✨ Core Concepts
Harmonious Physics: Witness a realistic world powered by the PyBullet physics engine.

A Body of Code: Breathe life into the arm defined in the two_link_arm.urdf file.

Guided Motion: Gently guide the arm's joints to a place of stillness using simple POSITION_CONTROL.

A Window to the World: Observe the simulation, the robot, and its fluid movements in real-time.

📂 The Two Elements
Simple Robot ARM.py: The script that awakens the world, summons the robot, and guides its journey.

two_link_arm.urdf: The robot's blueprint. It describes the form (link), the soul (joint), and the essence (physical and visual properties) of our creation.

🔧 Preparation
To begin this journey, you will need Python installed on your system.

Install the necessary companions (pybullet and numpy) using pip:

Bash

pip install pybullet numpy
Ensure harmony between the files:
For the script to find its companion, the two_link_arm.urdf file, they must reside together in the same directory.

🚀 Awakening the Simulation
To begin, simply invite the script to run from your terminal:

Bash

python "Simple Robot ARM.py"
The simulation window will appear, and the arm will begin its gentle movement toward the target.

⚙️ The Flow of the Simulation
Awakening: The script first opens a connection to the PyBullet physics engine, creating an empty space for our world.

Creation: A ground plane is introduced, and the robot arm is summoned from its URDF blueprint.

Guidance: The simulation enters a continuous loop. In each moment, the script sends gentle commands to the arm's joints, nudging them toward their target angles.

Observation: After each command, the world takes a small step forward in time, and the visualization is updated.

Stillness: Once the loop is complete, the simulation pauses, peacefully awaiting your signal (pressing Enter) before closing the connection.

💡 Finding Your Own Path
You are invited to alter the simulation and observe the changes.

Set a New Destination: In Simple Robot ARM.py, change the target_angle_j1 and target_angle_j2 variables to give the arm a new goal.

Change the Arm's Nature: Adjust pos_gain (Kp) and vel_gain (Kd) to alter how the arm approaches its target—whether gently or with more purpose.

Reshape the Robot: Explore the two_link_arm.urdf file. Change the shapes, colors, or masses of the links to create a new form for your robot.
