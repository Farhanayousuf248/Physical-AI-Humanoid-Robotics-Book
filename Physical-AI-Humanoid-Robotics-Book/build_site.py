#!/usr/bin/env python3
"""
Build static site for Physical AI Humanoid Robotics Book.
Converts Markdown chapters to HTML and creates a navigable website.
"""

import os
import markdown
import shutil
from pathlib import Path


def read_markdown_file(file_path: str) -> str:
    """Read and return content of markdown file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def convert_markdown_to_html(markdown_content: str) -> str:
    """Convert markdown content to HTML."""
    return markdown.markdown(markdown_content, extensions=['toc', 'fenced_code', 'codehilite'])


def create_html_template(title: str, content: str, toc_html: str = "") -> str:
    """Create HTML template with navigation."""
    template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - Physical AI Humanoid Robotics</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: white;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            text-align: center;
            margin-bottom: 30px;
        }}
        .nav {{
            background: #333;
            padding: 10px;
            margin-bottom: 20px;
        }}
        .nav a {{
            color: white;
            text-decoration: none;
            margin: 0 15px;
            padding: 5px 10px;
            border-radius: 3px;
        }}
        .nav a:hover {{
            background: #555;
        }}
        .content {{
            padding: 20px;
        }}
        .toc {{
            background: #f9f9f9;
            padding: 15px;
            border-radius: 5px;
            margin-bottom: 20px;
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            background: #333;
            color: white;
            margin-top: 40px;
        }}
        code {{
            background: #f4f4f4;
            padding: 2px 4px;
            border-radius: 3px;
        }}
        pre {{
            background: #f4f4f4;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        img {{
            max-width: 100%;
            height: auto;
        }}
        .robot-icon {{
            font-size: 2em;
            margin-bottom: 10px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <div class="robot-icon">🤖</div>
        <h1>Physical AI Humanoid Robotics</h1>
        <p>Building the Future of Intelligent Machines</p>
    </div>

    <div class="nav">
        <a href="index.html">Home</a>
        <a href="#chapters">Chapters</a>
        <a href="#examples">Examples</a>
        <a href="#specs">Specifications</a>
    </div>

    <div class="container">
        <div class="content">
            {toc_html}
            {content}
        </div>
    </div>

    <div class="footer">
        <p>&copy; 2025 Physical AI Humanoid Robotics Book. Building intelligent machines safely.</p>
    </div>
</body>
</html>"""
    return template


def build_site():
    """Build the static website."""
    # Create site directory
    site_dir = Path("site")
    site_dir.mkdir(exist_ok=True)

    # Read table of contents
    toc_path = Path("book/table-of-contents.md")
    toc_content = read_markdown_file(str(toc_path))
    toc_html = convert_markdown_to_html(toc_content)

    # Create index page
    index_content = f"""
# Welcome to Physical AI Humanoid Robotics

This comprehensive guide covers the design, construction, and programming of AI-powered humanoid robots that can interact with the physical world.

## About This Book

- **Focus**: Physical robots with AI capabilities
- **Approach**: Hardware + Software integration
- **Topics**: Mechanics, AI, Computer Vision, Control Systems
- **Goal**: Build safe, intelligent humanoid robots

## Table of Contents

{toc_html}

## Code Examples

Practical Python implementations for:

- Robot arm kinematics and control
- Computer vision for navigation
- Sensor data fusion
- Control algorithms

## Getting Started

1. Review the specifications and requirements
2. Study the mechanical design principles
3. Learn sensor integration techniques
4. Implement AI algorithms
5. Build and test your robot

## Safety First

⚠️ **Important**: This book covers robotics safety extensively. Always prioritize safety when building physical robots.

## Hardware Requirements

- Microcontroller (Arduino/Raspberry Pi)
- Servo motors and actuators
- Sensors (camera, IMU, ultrasonic)
- Mechanical components
- Power systems

## Community

Join the robotics community to share your projects and learn from others.
"""

    index_html = create_html_template("Home", convert_markdown_to_html(index_content), toc_html)
    (site_dir / "index.html").write_text(index_html, encoding='utf-8')

    # Create chapter pages
    chapters_dir = Path("book/chapters")
    for chapter_file in sorted(chapters_dir.glob("*.md")):
        chapter_content = read_markdown_file(str(chapter_file))
        chapter_html = convert_markdown_to_html(chapter_content)
        chapter_title = chapter_file.stem.replace('-', ' ').title()

        full_html = create_html_template(f"Chapter: {chapter_title}", chapter_html)
        output_name = chapter_file.stem.replace('_', '-')
        (site_dir / f"{output_name}.html").write_text(full_html, encoding='utf-8')

    # Copy examples directory
    examples_site_dir = site_dir / "examples"
    examples_site_dir.mkdir(exist_ok=True)

    # Copy Python files
    for example_file in Path("examples").glob("*.py"):
        shutil.copy2(example_file, examples_site_dir)

    # Create examples index page
    examples_content = """
# Code Examples

## Available Examples

### 1. Robot Arm Kinematics
Forward and inverse kinematics for robotic arms.
- [Python Code](examples/robot_arm_kinematics.py)

### 2. Computer Vision Navigation
Obstacle detection and path planning using OpenCV.
- [Python Code](examples/robot_vision_navigation.py)

### 3. Sensor Data Fusion
Kalman filtering for multi-sensor state estimation.
- [Python Code](examples/sensor_fusion.py)

## Running Examples

```bash
# Install dependencies
pip install numpy opencv-python

# Run any example
python examples/robot_arm_kinematics.py

# For vision examples, ensure camera is available
python examples/robot_vision_navigation.py
```

## Hardware Integration

These examples can be adapted for real hardware:
- Arduino/Raspberry Pi integration
- Motor control interfaces
- Sensor data acquisition
- Real-time control loops

## Testing

Each example includes error handling and can run in simulation mode for testing without hardware.
"""

    examples_html = create_html_template("Code Examples", convert_markdown_to_html(examples_content))
    (examples_site_dir / "index.html").write_text(examples_html, encoding='utf-8')

    # Create specs page
    spec_path = Path("specs/Physical-AI-Humanoid-Robotics-Book/spec.md")
    if spec_path.exists():
        spec_content = read_markdown_file(str(spec_path))
        spec_html = convert_markdown_to_html(spec_content)
        spec_page_html = create_html_template("Project Specifications", spec_html)
        (site_dir / "specs.html").write_text(spec_page_html, encoding='utf-8')

    print(f"Site built successfully in {site_dir}/")
    print("Open site/index.html in your browser to view the robotics book.")


if __name__ == "__main__":
    build_site()