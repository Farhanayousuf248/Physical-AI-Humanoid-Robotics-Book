# Basic Robot Arm Control Example

import time
import math

class RobotArm:
    """Simple 2D robot arm simulation."""

    def __init__(self, link1_length=1.0, link2_length=1.0):
        self.l1 = link1_length
        self.l2 = link2_length
        self.theta1 = 0.0  # Base joint angle
        self.theta2 = 0.0  # Elbow joint angle

    def forward_kinematics(self):
        """Calculate end-effector position from joint angles."""
        x = self.l1 * math.cos(self.theta1) + self.l2 * math.cos(self.theta1 + self.theta2)
        y = self.l1 * math.sin(self.theta1) + self.l2 * math.sin(self.theta1 + self.theta2)
        return x, y

    def inverse_kinematics(self, x, y):
        """Calculate joint angles for desired end-effector position."""
        # Cosine law for triangle formed by links
        dist = math.sqrt(x**2 + y**2)

        # Check if position is reachable
        if dist > (self.l1 + self.l2) or dist < abs(self.l1 - self.l2):
            raise ValueError("Position not reachable")

        # Calculate angles
        cos_theta2 = (x**2 + y**2 - self.l1**2 - self.l2**2) / (2 * self.l1 * self.l2)
        theta2 = math.acos(cos_theta2)

        # Two possible solutions for elbow up/down
        theta1 = math.atan2(y, x) - math.atan2(self.l2 * math.sin(theta2),
                                               self.l1 + self.l2 * math.cos(theta2))

        return theta1, theta2

    def move_to(self, x, y, speed=1.0):
        """Move arm to specified position."""
        try:
            theta1_target, theta2_target = self.inverse_kinematics(x, y)

            # Simple linear interpolation for movement
            steps = 50
            for i in range(steps + 1):
                t = i / steps
                self.theta1 = (1 - t) * self.theta1 + t * theta1_target
                self.theta2 = (1 - t) * self.theta2 + t * theta2_target
                time.sleep(0.02 / speed)  # Movement speed

            print(f"Moved to position ({x:.2f}, {y:.2f})")
            return True

        except ValueError as e:
            print(f"Cannot reach position: {e}")
            return False

# Example usage
if __name__ == "__main__":
    arm = RobotArm()

    # Draw a circle
    radius = 1.0
    points = 20

    print("Drawing a circle with robot arm...")
    for i in range(points + 1):
        angle = 2 * math.pi * i / points
        x = radius * math.cos(angle)
        y = radius * math.sin(angle)
        arm.move_to(x, y, speed=2.0)

    print("Circle drawing complete!")