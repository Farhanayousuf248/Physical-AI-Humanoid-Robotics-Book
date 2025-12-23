# Sensor Data Processing and Fusion

import numpy as np
import time
from typing import List, Tuple

class SensorFusion:
    """Multi-sensor data fusion for robot state estimation."""

    def __init__(self):
        self.position = np.array([0.0, 0.0, 0.0])  # x, y, z
        self.velocity = np.array([0.0, 0.0, 0.0])
        self.orientation = np.array([0.0, 0.0, 0.0])  # roll, pitch, yaw

        # Kalman filter state
        self.state = np.zeros(9)  # position (3), velocity (3), orientation (3)
        self.P = np.eye(9) * 0.1  # covariance matrix

        # Process noise
        self.Q = np.eye(9) * 0.01

        # Measurement noise
        self.R = np.eye(6) * 0.1  # GPS (3) + IMU (3)

    def predict(self, dt: float):
        """Kalman filter prediction step."""
        # State transition matrix (constant velocity model)
        F = np.eye(9)
        F[0:3, 3:6] = np.eye(3) * dt  # position += velocity * dt

        # Predict state
        self.state = F @ self.state

        # Predict covariance
        self.P = F @ self.P @ F.T + self.Q

    def update_gps(self, gps_position: np.ndarray):
        """Update with GPS measurement."""
        # Measurement matrix for GPS (only position)
        H = np.zeros((3, 9))
        H[0:3, 0:3] = np.eye(3)

        # Measurement
        z = gps_position

        # Innovation
        y = z - H @ self.state

        # Innovation covariance
        S = H @ self.P @ H.T + self.R[0:3, 0:3]

        # Kalman gain
        K = self.P @ H.T @ np.linalg.inv(S)

        # Update state
        self.state = self.state + K @ y

        # Update covariance
        self.P = (np.eye(9) - K @ H) @ self.P

    def update_imu(self, accel: np.ndarray, gyro: np.ndarray, dt: float):
        """Update with IMU measurements."""
        # Integrate gyroscope for orientation
        self.orientation += gyro * dt

        # Use accelerometer for velocity estimation (simplified)
        # In practice, this would be more complex with gravity compensation
        accel_world = self.rotate_vector(accel, self.orientation)
        accel_world[2] -= 9.81  # Remove gravity

        self.velocity += accel_world * dt

    def rotate_vector(self, vector: np.ndarray, angles: np.ndarray) -> np.ndarray:
        """Rotate vector by Euler angles (simplified rotation)."""
        roll, pitch, yaw = angles

        # Rotation matrix (Z-Y-X Euler angles)
        Rx = np.array([[1, 0, 0],
                      [0, np.cos(roll), -np.sin(roll)],
                      [0, np.sin(roll), np.cos(roll)]])

        Ry = np.array([[np.cos(pitch), 0, np.sin(pitch)],
                      [0, 1, 0],
                      [-np.sin(pitch), 0, np.cos(pitch)]])

        Rz = np.array([[np.cos(yaw), -np.sin(yaw), 0],
                      [np.sin(yaw), np.cos(yaw), 0],
                      [0, 0, 1]])

        R = Rz @ Ry @ Rx
        return R @ vector

    def get_state(self) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Get current estimated state."""
        position = self.state[0:3]
        velocity = self.state[3:6]
        orientation = self.state[6:9]

        return position, velocity, orientation

# Example usage
if __name__ == "__main__":
    fusion = SensorFusion()

    print("Sensor fusion simulation starting...")

    # Simulate sensor readings
    dt = 0.1  # 10Hz update rate

    for i in range(100):
        # Simulate GPS measurement (with some noise)
        true_pos = np.array([i * 0.1, 0.0, 0.0])
        gps_noise = np.random.normal(0, 0.5, 3)
        gps_measurement = true_pos + gps_noise

        # Simulate IMU measurements
        accel = np.array([0.0, 0.0, 9.81]) + np.random.normal(0, 0.1, 3)
        gyro = np.array([0.0, 0.0, 0.0]) + np.random.normal(0, 0.01, 3)

        # Predict step
        fusion.predict(dt)

        # Update with measurements
        fusion.update_gps(gps_measurement)
        fusion.update_imu(accel, gyro, dt)

        # Get estimated state
        pos, vel, ori = fusion.get_state()

        if i % 10 == 0:
            print(".2f"
                  ".2f")

    print("Sensor fusion simulation complete!")