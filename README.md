
# Lift Tracker

<img width="746" height="465" alt="Screenshot 2026-12-03 131746" src="https://github.com/user-attachments/assets/bcc5fc49-5a50-4682-8019-fad011ae4ce4" />

<p>
  <a href="https://github.com/ADiazHernandez/Lifting-Tracker/releases/latest">
    <img src="https://img.shields.io/badge/Download-Windows-E88A25?style=for-the-badge&logo=windows&logoColor=white" alt="Download for Windows">
  </a>
</p>

A Python-based desktop application designed to help powerlifters track their strength progression, estimate one-rep maximums, and generate workouts.

## Project Overview

Lift Tracker was developed as my introductory Python programming final project at the University of Wisconsin–Platteville.

As someone who participates in powerlifting, I wanted to combine my personal interests with the programming concepts I learned throughout the semester to create a practical and visually appealing desktop application.

## Features

- Dashboard displaying squat, bench press, and deadlift progress
- Combined powerlifting total tracking
- Comparison between recent and previous lift entries
- Persistent local data storage using JSON
- One-rep maximum calculator with four estimation formulas
- Randomized workout generator
- Automatically resizing user interface
- Custom application branding and fonts
- Standalone Windows executable

## Application Preview

### Dashboard

<img width="746" height="465" alt="Screenshot 2026-12-03 131746" src="https://github.com/user-attachments/assets/bcc5fc49-5a50-4682-8019-fad011ae4ce4" />

### Compound Lift Logging

<img width="747" height="465" alt="image" src="https://github.com/user-attachments/assets/30a587a1-bd3b-4de4-b94d-64f03f0a7a9f" />

### One-Rep Max Calculator

<img width="743" height="464" alt="Screenshot 2026-12-03 131755" src="https://github.com/user-attachments/assets/a8d484bc-9af0-4811-b6ec-fd300debae53" />

### Random Workout Generator

<img width="744" height="465" alt="Screenshot 2026-12-03 132153" src="https://github.com/user-attachments/assets/fc776c83-f279-49bd-987f-dc7cd819c1ff" />

## Technologies & Development Tools

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-1F6AA5?style=for-the-badge)
![JSON](https://img.shields.io/badge/JSON-000000?style=for-the-badge&logo=json&logoColor=white)
![PyInstaller](https://img.shields.io/badge/PyInstaller-FF8C00?style=for-the-badge)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=for-the-badge)
![AI-Assisted Development](https://img.shields.io/badge/AI-Assisted_Development-7C3AED?style=for-the-badge)

## Programming Concepts

- Object-oriented programming
- Classes and inheritance
- Functions and modular programming
- Conditional statements
- For and while loops
- Lists and dictionaries
- String manipulation
- File handling
- Randomization
- Graphical user interface development

## Installation

### Windows Executable

1. Download the latest ZIP file from the Releases section.
2. Extract the entire ZIP file.
3. Open the Lift Tracker folder.
4. Run Lift Tracker.exe.

Python is not required to run the packaged application.

### Running from Source

Install the required dependencies:

    python -m pip install -r requirements.txt

Launch the application:

    python main.py

### System Requirements

- Windows 10 or Windows 11
- Python 3 (only required when running from source)
- A graphical desktop environment

**Note:** Lift Tracker is a desktop GUI application. Headless environments, such as GitHub Codespaces, do not support running the application directly without additional graphical display configuration.

## Development Experience

Through this project, I expanded my understanding of Python programming by developing a multi-page desktop application. I gained practical experience in object-oriented programming, graphical user interface development, data management, debugging, and software distribution.

One of my primary goals was to challenge myself beyond traditional console-based programming and create an application that could be distributed and used independently.

AI assistance was used for selected portions of the development process, technical guidance, and troubleshooting. This project also involved independently implementing programming concepts and application functionality.

## Future Improvements

- Historical strength progression graphs
- Custom workout creation
- Additional exercise tracking
- Improved workout customization
- Additional user interface customization

## Testing & Compatibility

Lift Tracker was successfully tested in a separate Windows virtual machine to verify that the packaged application runs independently of the original development environment.

The application was downloaded directly from GitHub Releases, extracted, and successfully launched without requiring a separate Python installation.
