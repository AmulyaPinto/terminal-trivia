# Terminal Trivia Game
A menu-based trivia quiz built in Python, played entirely in the terminal. Test your knowledge across geography, science, history, literature, movies, and sports, and see how you stack up on a persistent leaderboard.

## Features
- **50 trivia questions** across six categories, each with four answer choices to choose from.
- **Shuffled question order** - every playthrough presents questions in a different sequence.
- **Shuffled answer choices** - the correct answer's alphabetic label changes each time a question is asked, so repeat players can't memorise label patterns.
- **Quit anytime** - type `quit` during the quiz to stop early and still see your score based on how far you got.
- **Persistent leaderboard** - scores are saved to a file and preserved across sessions, sorted from highest to lowest.
- **Percentage-based scoring** with feedback tiers (Excellent/ Not bad/ Keep practising).

## How to Play
1. Run the script on your preferred code editor.
2. Read the short intro explaining how input works.
3. From the main menu, choose:
   - **1** to play the trivia quiz
   - **2** to view the leaderboard
   - **3** to exit 
4. When starting the quiz you are prompted to enter your name to save your score to the leaderboard.
5. When playing, type `a`, `b`, `c`, or `d` and press Enter to answer each question or type `quit` at any point to stop and see your results.

## How it Works (Technical Overview)
- Each question is represented as a `Question` object (`prompt`, `choices`, `answer`), all stored in a `question_bank` list.
- `run_quiz()` shuffles a copy of the question bank and loops through it, calling `ask_question()` for each one.
- `ask_question()` then shuffles a copy of that question's choices, tracks where the correct answer landed after shuffling, and checks the player's input against that new position. This method prevents the original question data from being permanently altered.
- Scores are written to `leaderboard.txt` using file I/O in append mode, so every playthrough's score is preserved rather than overwritten.
- The leaderboard is read back in, sorted by score (highest first), and displayed on request.

## Requirements
- Python 3
- No external libraries, uses only Python's built-in `random` module

## Running the Game
```
python terminal_trivia.py
```


Built as a final project to practise coding in Python.
