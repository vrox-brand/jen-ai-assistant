# Jen school showcase

This fork adapts the open-source Jen desktop assistant for a focused school demonstration.

## Voice commands
- **"Hey Jen, open school website"** opens the school website project at https://opjsa.onrender.com.
- **"Hey Jen, open games"** opens the local Games & Puzzles page.
- **"Hey Jen, play Tic-Tac-Toe"** opens the local Games & Puzzles page.
- **"Hey Jen, open Sudoku solver"** opens the local Games & Puzzles page.

## Offline demonstrations
The self-contained page at `native/showcase/index.html` includes:
- **Sudoku Solver:** validates an 81-cell puzzle, checks duplicate clues, then uses recursive backtracking.
- **Tic-Tac-Toe:** a playable human-vs-computer game with a minimax opponent.

Both demos run locally in the browser and need neither an AI model nor internet. Opening the school website does require internet.

## Wake phrase
The included detector uses a trained ONNX model for **Hey Jen**. Changing a displayed string does not retrain that acoustic model, so an arbitrary new wake phrase is not a one-line change. A different phrase needs a compatible trained wake-word model and testing. The transcript normalizer is not the wake-word detector.

## What to tell judges
"Jen is based on the open-source Jen project. We forked it and used AI-assisted development to adapt it for a focused school showcase. The original desktop shell, speech pipeline and local model integration come from the upstream project. Our showcase additions are the school-site shortcut and the offline Sudoku and Tic-Tac-Toe demos."

Keep the upstream author's attribution and the repository's GPL-3.0 license. Do not describe this as reverse-engineering ChatGPT Skydive.
