from bosdyn.client.docking import DockingClient, blocking_undock, blocking_dock_robot
from bosdyn.client.power import PowerClient, power_on_motors
import time

def undock_robot(robot, timeout_sec: float = 60.0):
    # ensure services
    robot.ensure_client(DockingClient.default_service_name)
    power_on_motors(robot.ensure_client(PowerClient.default_service_name), timeout_sec=30)

    # small settle time for motors
    time.sleep(1.5)

    # try once; if it errors or returns too fast, try one more time
    try:
        blocking_undock(robot, timeout=timeout_sec)
        return
    except Exception:
        pass  # retry below

    time.sleep(1.5)  # brief pause before retry
    blocking_undock(robot, timeout=timeout_sec)

def dock_robot(robot, dock_id: int = 520, timeout_sec: float = 60.0):
    robot.ensure_client(DockingClient.default_service_name)
    # ✅ make sure motors are on
    power_on_motors(robot.ensure_client(PowerClient.default_service_name), timeout_sec=30)
    blocking_dock_robot(robot, dock_id=dock_id, timeout=timeout_sec)
