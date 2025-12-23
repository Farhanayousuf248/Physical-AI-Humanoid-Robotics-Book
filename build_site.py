#!/usr/bin/env python3
"""
Build static site for AI Learning for All book.
Converts Markdown chapters to HTML and creates a navigable website.
"""

import os
import markdown
import shutil
from pathlib import Path
from typing import List, Dict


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
<html lang="ur" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - AI Learning for All</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            margin: 0;
            padding: 0;
            background-color: #f5f5f5;
            direction: rtl;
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
    </style>
</head>
<body>
    <div class="header">
        <h1>AI Learning for All</h1>
        <p>Lead Author: Farhana Yousuf</p>
    </div>

    <div class="nav">
        <a href="index.html">Home</a>
        <a href="#chapters">Chapters</a>
        <a href="#examples">Examples</a>
    </div>

    <div class="container">
        <div class="content">
            {toc_html}
            {content}
        </div>
    </div>

    <div class="footer">
        <p>&copy; 2025 AI Learning for All. Built with SpecKit SDD.</p>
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
# Welcome to AI Learning for All

This comprehensive guide teaches Artificial Intelligence concepts in Urdu and English, making AI accessible to everyone.

## About This Book

- **Language**: Urdu-English mix with metaphors
- **Approach**: Practical examples with real code
- **Topics**: Neural Networks, Deep Learning, NLP, Computer Vision
- **Lead Author**: Farhana Yousuf

## Table of Contents

{toc_html}

## Code Examples

All examples are available in both Python and Jupyter notebook formats:

- Neural Network Example
- Deep Learning CNN Example
- NLP Sentiment Analysis
- Computer Vision Face Detection

## Getting Started

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run examples: `python examples/neural_network_example.py`
4. Run tests: `pytest examples/`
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
        (site_dir / f"{chapter_file.stem}.html").write_text(full_html, encoding='utf-8')

    # Copy examples directory
    examples_site_dir = site_dir / "examples"
    examples_site_dir.mkdir(exist_ok=True)

    # Copy Python files and notebooks
    for example_file in Path("examples").glob("*.py"):
        shutil.copy2(example_file, examples_site_dir)

    for notebook_file in Path("examples").glob("*.ipynb"):
        shutil.copy2(notebook_file, examples_site_dir)

    # Copy images
    images_dir = Path("examples/images")
    if images_dir.exists():
        site_images_dir = site_dir / "images"
        site_images_dir.mkdir(exist_ok=True)
        for img_file in images_dir.glob("*"):
            shutil.copy2(img_file, site_images_dir)

    # Copy detected faces image
    detected_faces = Path("detected_faces.jpg")
    if detected_faces.exists():
        shutil.copy2(detected_faces, site_dir)

    # Create examples index page
    examples_content = """
# Code Examples

## Available Examples

### 1. Neural Network Example
Basic neural network for MNIST digit classification.
- [Python Code](examples/neural_network_example.py)
- [Jupyter Notebook](examples/neural_network_example.ipynb)

### 2. Deep Learning CNN Example
Convolutional Neural Network for MNIST classification.
- [Python Code](examples/deep_learning_cnn_example.py)
- [Jupyter Notebook](examples/deep_learning_cnn_example.ipynb)

### 3. NLP Sentiment Analysis
Movie review sentiment classification using TF-IDF and Logistic Regression.
- [Python Code](examples/nlp_sentiment_example.py)
- [Jupyter Notebook](examples/nlp_sentiment_example.ipynb)

### 4. Computer Vision Face Detection
Face detection using OpenCV Haar cascades.
- [Python Code](examples/computer_vision_face_detection.py)
- [Jupyter Notebook](examples/computer_vision_face_detection.py.ipynb)

## Running Examples

```bash
# Install dependencies
pip install tensorflow scikit-learn nltk opencv-python matplotlib seaborn

# Run any example
python examples/neural_network_example.py

# Run tests
pytest examples/
```

## Test Results

All examples include comprehensive pytest tests ensuring code quality and correctness.
"""

    examples_html = create_html_template("Code Examples", convert_markdown_to_html(examples_content))
    (examples_site_dir / "index.html").write_text(examples_html, encoding='utf-8')

    print(f"Site built successfully in {site_dir}/")
    print("Open site/index.html in your browser to view the book.")


if __name__ == "__main__":
    build_site()