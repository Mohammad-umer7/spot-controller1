# robot_modules/movement.py
from bosdyn.client.robot_command import RobotCommandClient, blocking_stand, blocking_sit

def stand_robot(robot, timeout_sec: float = 10.0):
    """Stand the robot up (blocking)."""
    cmd_client = robot.ensure_client(RobotCommandClient.default_service_name)
    blocking_stand(cmd_client, timeout_sec=timeout_sec)

def sit_robot(robot, timeout_sec: float = 10.0):
    """Sit the robot down (blocking)."""
    cmd_client = robot.ensure_client(RobotCommandClient.default_service_name)
    blocking_sit(cmd_client, timeout_sec=timeout_sec)
# robot_modules/movement.py (append below your stand/sit)
import time
from bosdyn.client.robot_command import RobotCommandBuilder, RobotCommandClient

def velocity_move(robot, v_x: float, v_y: float, v_rot: float, duration: float = 0.3):
    """
    Send a velocity command for a short duration.
    v_x  = forward/back  (m/s, +forward, -backward)
    v_y  = strafe left/right (m/s, +left, -right)
    v_rot = yaw rate (rad/s, +CCW left turn, -CW right turn)
    duration = how long to sustain this command
    """
    cmd_client = robot.ensure_client(RobotCommandClient.default_service_name)
    cmd = RobotCommandBuilder.synchro_velocity_command(v_x=v_x, v_y=v_y, v_rot=v_rot)
    cmd_client.robot_command(cmd, end_time_secs=time.time() + duration)

def velocity_stop(robot):
    """Quick stop: send zero velocities briefly."""
    velocity_move(robot, 0.0, 0.0, 0.0, duration=0.15)

