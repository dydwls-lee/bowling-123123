# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

This repository is currently empty aside from a Python 3.14 virtualenv (`.venv`) and PyCharm project
files (`.idea`). No source code, test files, or dependency manifests (`pyproject.toml`, `requirements.txt`)
exist yet. The project is set up for a TDD kata implemented in Python.

## The kata: Bowling Game Score Calculator

Implement a program that computes the final score of one game of American ten-pin bowling, given a
valid sequence of rolls. Per the kata's scope, do **not** implement:

- Validation that individual rolls are legal (e.g., pin counts in range).
- Validation that the number of rolls/frames is correct.
- Mid-game (running) scores — only the final total is required.

### Required interface

A `Game` class with two methods:

- `roll(pins: int) -> None` — called once per ball thrown; `pins` is the number of pins knocked down.
- `score() -> int` — returns the total score for the game.

### Scoring rules

- **Spare**: two rolls in a frame total 10 pins. Bonus = pins knocked down on the *next single roll*.
- **Strike**: first roll in a frame knocks down all 10 pins (frame ends after one roll). Bonus = pins
  knocked down on the *next two rolls*.
- **10th frame**: if the player rolls a spare or strike in the 10th frame, they get fill ball(s) to
  complete scoring, up to a maximum of three rolls in that frame.

## Working conventions

- This is a TDD kata: write a failing test first, then the minimal implementation to pass it, then
  refactor, repeating frame-by-frame (open frame → spare → strike → 10th-frame edge cases → perfect game).
- Since no test framework is declared yet, set one up (`pytest` is the natural choice for this Python
  project) before writing the first test, and record the run command here once established.
