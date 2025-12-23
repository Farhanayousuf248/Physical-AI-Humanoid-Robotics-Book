# Computer Vision for Robot Navigation

import cv2
import numpy as np

class RobotVision:
    """Computer vision system for robot navigation."""

    def __init__(self):
        self.cap = None

    def initialize_camera(self, camera_id=0):
        """Initialize camera for vision processing."""
        self.cap = cv2.VideoCapture(camera_id)
        if not self.cap.isOpened():
            raise RuntimeError("Could not open camera")

        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)

        print("Camera initialized successfully")

    def detect_obstacles(self, frame):
        """Detect obstacles in the frame using edge detection."""
        # Convert to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian blur to reduce noise
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)

        # Edge detection
        edges = cv2.Canny(blurred, 50, 150)

        # Find contours
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        obstacles = []
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 100:  # Filter small contours
                x, y, w, h = cv2.boundingRect(contour)
                obstacles.append((x, y, w, h))

        return obstacles

    def find_path(self, frame, target_x=None):
        """Find a clear path through obstacles."""
        height, width = frame.shape[:2]

        if target_x is None:
            target_x = width // 2

        # Get obstacles
        obstacles = self.detect_obstacles(frame)

        # Simple path finding - find largest gap between obstacles
        if not obstacles:
            return target_x  # No obstacles, go straight

        # Sort obstacles by x position
        obstacles.sort(key=lambda x: x[0])

        # Find gaps between obstacles
        gaps = []
        prev_end = 0

        for obs in obstacles:
            gap_start = prev_end
            gap_end = obs[0]
            if gap_end - gap_start > 50:  # Minimum gap width
                gaps.append((gap_start, gap_end))
            prev_end = max(prev_end, obs[0] + obs[2])

        # Add gap after last obstacle
        if width - prev_end > 50:
            gaps.append((prev_end, width))

        if not gaps:
            return width // 2  # No clear path, go center

        # Choose largest gap
        largest_gap = max(gaps, key=lambda g: g[1] - g[0])
        path_x = (largest_gap[0] + largest_gap[1]) // 2

        return path_x

    def process_frame(self, frame):
        """Process a single frame and return navigation decision."""
        # Detect obstacles
        obstacles = self.detect_obstacles(frame)

        # Find optimal path
        path_x = self.find_path(frame)

        # Draw visualization
        vis_frame = frame.copy()

        # Draw obstacles
        for x, y, w, h in obstacles:
            cv2.rectangle(vis_frame, (x, y), (x+w, y+h), (0, 0, 255), 2)

        # Draw path line
        height = frame.shape[0]
        cv2.line(vis_frame, (path_x, 0), (path_x, height), (0, 255, 0), 3)

        return vis_frame, path_x, len(obstacles)

    def release(self):
        """Release camera resources."""
        if self.cap:
            self.cap.release()

# Example usage
if __name__ == "__main__":
    vision = RobotVision()

    try:
        vision.initialize_camera()

        print("Vision system active. Press 'q' to quit.")

        while True:
            ret, frame = vision.cap.read()
            if not ret:
                break

            # Process frame
            vis_frame, path_x, obstacle_count = vision.process_frame(frame)

            # Display info
            cv2.putText(vis_frame, f"Obstacles: {obstacle_count}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            cv2.putText(vis_frame, f"Path: {path_x}", (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

            cv2.imshow('Robot Vision', vis_frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    finally:
        vision.release()
        cv2.destroyAllWindows()