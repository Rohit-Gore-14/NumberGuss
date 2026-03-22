# Number Guessing Game

A simple Python number guessing game where the player tries to guess a random number between **1 and 100** within a limited number of chances.

## Features

- Random number generation
- Three difficulty levels:
  - **Easy**: 10 chances
  - **Medium**: 5 chances
  - **Hard**: 3 chances
- Feedback after each guess:
  - If the guess is too high
  - If the guess is too low
- Displays remaining chances
- Win and lose messages

## How the Game Works

1. The program selects a random number between **1 and 100**.
2. The player selects a difficulty level.
3. Based on the selected difficulty, the player gets a fixed number of chances.
4. The player enters guesses until:
   - they guess the correct number, or
   - they run out of chances

## Requirements

- Python 3.x

## How to Run

1. Make sure Python is installed.
2. Save the code in a file, for example:

```bash
number_guessing_game.py