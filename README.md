# ICS3U Python Projects

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.x-008000?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Archived-lightgrey)
![License](https://img.shields.io/badge/License-MIT-blue)

> **Archived Coursework:** This repository is an archived collection of Grade 11 Computer Science (ICS3U) projects migrated from Replit for portfolio preservation. Original iterations and legacy drafts are preserved alongside final versions.

## Overview

A structured archive of Python coursework progressing from foundational console utilities and branching text adventures to modular multi-file architecture and 2D graphics, animations, and interactive physics/collision demos built with Pygame.

## Key Features

### `Basics/` — Console Applications & Core Python
* **Haunted House Adventure (`Adventure.py` & `AdventureObjects.py`):** An 11-room navigable haunted house text adventure (`n`/`e`/`s`/`w` and `escape`) with a hidden trapdoor puzzle (`run` in the storage room) that unlocks a secret achievement. Implemented twice: first using a 2D adjacency list (`Adventure.py`) and later refactored into an object-oriented `Room` class (`AdventureObjects.py`).
* **Choose Your Own Adventure (`CYOA.py`):** Branching narrative game with 3 primary paths (alleyway, abandoned library, rusted metal door), 6 distinct outcomes, and a hidden cheat-code secret ending.
* **Golf Score Tracker (`GolfScoresMark.py`, `GolfScoresMarkOld.py`, `test.py`):** Par-relative golf scorecard (`bogey`, `par`, `birdie`, `eagle`) with `try/except` numeric input validation and custom hole counts. Includes the final two-player version with winner/tie evaluation (`GolfScoresMark.py`), an earlier single-player version (`GolfScoresMarkOld.py`), and a duplicate testing copy of the two-player script (`test.py`).
* **Password Generator (`PasswordGenerator.py`):** Generates three password suggestions from user inputs using string slicing, case manipulation, string reversal, tuple joining, and randomized component selection.
* **Bill Splitter (`SplitTheBill.py`):** Calculates tax, tip, combined subtotal, and rounded per-person share from user-entered percentages.
* **Mad Libs (`MadLibs.py`):** Interactive story generator with timed pauses (`time.sleep`) and randomized twists (`random.choice`).
* **Hello World (`MyFirstProgram.py`):** Introductory first script.

### `Zodiac/` — Modular Multi-File Program
* **Zodiac Compatibility Checker (`main.py`):** Splits date parsing, zodiac classification, and compatibility matching into dedicated modules, accompanied by original plain-text usage notes (`readme.txt`):
  * `findBirthdate2.py`: Validates `YYYY Month DD` inputs using full month names and case normalization.
  * `determineZodiac2.py`: Maps parsed month/day pairs to all 12 Western zodiac signs.
  * `determineCompatibility.py`: Uses an element lookup dictionary (`Fire`, `Earth`, `Air`, `Water`) to determine whether two signs share the same element.
* **Legacy Subprograms (`unused and old subprogram/`):** Preserves the earlier numeric-month implementation (`findBirthdate.py` accepting `YYYY/MM/DD` input and `determineZodiac.py` matching integer months 1–12), along with an archived `old/` subfolder.

### `Graphics/` — 2D Graphics, Animation & Interactive Pygame
* **Interactive Car & Sun Sandbox (`ControlMark/main.py`):** Interactive 1000×800 Pygame scene with background music and explosion SFX (`pygame.mixer`), keyboard-controlled car movement (`Left`/`Right` arrows with screen boundary clamping), mouse-tracking sun physics, animated flying birds, and `pygame.Rect` collision detection triggering concentric-circle explosions.
* **Crazy Shapes OOP Simulation (`Classes.py`):** Instantiates 1,000 `Rectangle` and 1,000 `Ellipse` objects (2,000 total) with randomized positions, dimensions, RGB colors, and velocities that bounce off window boundaries at 60 FPS.
* **Collision Animation (`Animation.py`):** 60 FPS animated sequence depicting a reversing car colliding with a character, triggering a multi-layered explosion over a procedurally generated sky gradient and grass foreground.
* **Vector Scene (`CreateAPicture.py`):** Static Pygame composition built with primitive shapes (`polygon`, `rect`, `circle`, `ellipse`, `line`, `arc`).

## Tech Stack & Architecture

* **Language:** Python 3
* **External Library:** `pygame` (required only for scripts in `Graphics/`)
* **Standard Library Modules:** `random`, `time`, `os`

```text
ics3u-python-projects/
├── Basics/
│   ├── Adventure.py              # List-based haunted house adventure
│   ├── AdventureObjects.py       # OOP Room-class haunted house adventure
│   ├── CYOA.py                   # Branching Choose Your Own Adventure
│   ├── GolfScoresMark.py         # Final 2-player golf score counter
│   ├── GolfScoresMarkOld.py      # Earlier 1-player golf score counter
│   ├── test.py                   # Working/test copy of 2-player golf counter
│   ├── MadLibs.py                # Timed Mad Libs story generator
│   ├── MyFirstProgram.py         # Hello World
│   ├── PasswordGenerator.py      # String-manipulation password suggester
│   └── SplitTheBill.py           # Restaurant tax/tip/split calculator
├── Zodiac/
│   ├── main.py                   # Entry point (imports the 3 modules below)
│   ├── findBirthdate2.py         # Date input & validation (YYYY Month DD)
│   ├── determineZodiac2.py       # Date-to-zodiac-sign mapping
│   ├── determineCompatibility.py # Elemental compatibility dictionary lookup
│   ├── readme.txt                # Original plain-text assignment notes
│   └── unused and old subprogram/
│       ├── findBirthdate.py      # Earlier numeric date parser (YYYY/MM/DD)
│       ├── determineZodiac.py    # Earlier numeric month zodiac mapper
│       └── old/                  # Earlier archived drafts
└── Graphics/
    ├── Animation.py              # Automated car-collision animation
    ├── Classes.py                # 2,000-object bouncing shapes OOP demo
    ├── CreateAPicture.py         # Static Pygame vector drawing
    └── ControlMark/
        ├── main.py               # Interactive keyboard/mouse game with audio
        ├── Images/               # background.jpg, birds.gif
        └── Sounds/               # music.mp3, explosion.mp3
```

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/ics3u-python-projects.git
   cd ics3u-python-projects
   ```

2. **Install Pygame** *(only required for the `Graphics/` projects)*:
   ```bash
   pip install pygame
   ```

3. **Run any project:**
   ```bash
   # Basics (CLI)
   python Basics/AdventureObjects.py
   python Basics/GolfScoresMark.py
   python Basics/PasswordGenerator.py

   # Zodiac (modular CLI)
   python Zodiac/main.py

   # Graphics (Pygame)
   python Graphics/Classes.py
   python Graphics/Animation.py
   python Graphics/ControlMark/main.py
   ```
