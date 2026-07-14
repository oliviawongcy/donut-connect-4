# 🍩 Donut Connect 4

A cute, custom version of Connect 4 — built from scratch in Python using Pygame, with a soft pink "clean girl aesthetic" and donuts instead of traditional discs.

Built independently as coursework for BSc Creative Robotics at UAL.

![Game screenshot](images/pic.png)

## About

Connect 4 was first trademarked in 1974 and has been played worldwide since, often described as a blend of vertical checkers and tic-tac-toe. This version keeps the classic 7×6 board and rules, but reimagines the visuals: vanilla and chocolate donuts replace the usual red-and-yellow discs, set against a soft pink colour palette inspired by Gen Z design trends (Phia, Glossier).

I built this because Connect 4 has always been a game I play with my family, and I don't currently have my physical set — this digital version lets me play it withgit add pic.png README.md friends anytime, styled the way I actually like.

## Rules

- Two players take turns dropping donuts into a 7×6 grid (42 spaces total, 21 tiles per player)
- Player 1 = vanilla donut, Player 2 = chocolate donut
- Tiles can't be removed once placed, and each column holds a maximum of 6
- First player to connect 4 in a row — horizontally, vertically, or diagonally (either direction) — wins
- If all 42 spaces fill with no winner, the game is a draw
- Scores persist across sessions (saved to disk) until "Reset All" is pressed

## Features

- Full win detection: horizontal, vertical, and both diagonal directions
- Hover preview donuts above the board that switch colour with the current player's turn
- Persistent score tracking saved to `data/scores.json`, reloaded automatically on relaunch
- "New Game" (resets board only) and "Reset All" (resets board + scores) buttons
- Custom Georgia typeface styling and a soft pink UI built entirely with Pygame's drawing primitives

## Project structure

```
donut-connect-4/
├── main.py          # Game loop, event handling, coordinates game_logic.py and ui.py
├── game_logic.py     # Core rules: donut placement, win detection, board reset
├── player.py         # Player class (id, name, donut type, score)
├── save.py           # Reads/writes scores.json for persistent scoring
├── ui.py              # All colours, fonts, positioning, and drawing functions
├── data/
│   └── scores.json   # Stores each player's current score
├── fonts/
│   ├── georgia.ttf
│   ├── georgiab.ttf
│   └── Georgia_Bold_Italic.ttf
└── images/
    ├── vanilla_donut.png
    └── chocolate_donut.png
```

## How to run

**Requirements:** Python 3.13+ and Pygame

```bash
pip install pygame
python main.py
```

Click any column above the board to drop your donut. First to connect 4 wins the round — scores carry over between rounds until you hit "Reset All".

## Design process

Before writing any code, I generated an initial UI mock-up in Lovable to visualise the layout, then built it in Pygame from scratch — working out board positioning, hover states, win-check logic, and score persistence through iterative testing and debugging (documented in full in my coursework write-up).

## Possible future additions

- Donut "upgrades" unlocked after wins or win streaks
- Animated donut drop instead of an instant snap into place
- Confetti animation on win
- Customisable player names and donut skins
- A simple AI opponent with difficulty levels
- A spin-wheel to randomise who goes first

## Author

Olivia Wong — BSc Creative Robotics, University of the Arts London
