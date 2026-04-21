"""Puzzle generation and management."""

import random
from constants import *


class Puzzle:
    """Represents a single puzzle."""
    
    def __init__(self, puzzle_type, question, answer, hint="", timer=20):
        self.type = puzzle_type
        self.question = question
        self.answer = str(answer).lower()
        self.hint = hint
        self.timer = timer
        self.timer_max = timer
        self.input = ""


def generate_math_puzzle(difficulty=1):
    """Generate a math puzzle based on difficulty."""
    a = random_int(1, 8 * difficulty)
    b = random_int(1, 6 * difficulty)
    
    if difficulty <= 2:
        ops = ['+', '-']
    elif difficulty <= 4:
        ops = ['+', '-', '*']
    else:
        ops = ['+', '-', '*', '/']
    
    op = random.choice(ops)
    
    if op == '/':
        b = random_int(1, 6)
        a = b * random_int(1, 4)
    elif op == '-' and b > a and difficulty < 3:
        a, b = b, a
    
    if op == '+':
        ans = a + b
    elif op == '-':
        ans = a - b
    elif op == '*':
        ans = a * b
    else:  # '/'
        ans = a / b
    
    question = f"{a} {op} {b} = ?"
    return Puzzle(PUZZLE_MATH, question, ans, "", 20 - difficulty * 2)


def generate_sequence_puzzle(difficulty=1):
    """Generate a sequence puzzle."""
    start = random_int(2, 8)
    step = random_int(2, 7)
    seq = [start, start + step, start + step * 2, start + step * 3]
    question = f"Complete the sequence:\n{seq[0]}, {seq[1]}, {seq[2]}, ___"
    return Puzzle(PUZZLE_SEQUENCE, question, seq[3], "", 20 - difficulty * 2)


def generate_riddle_puzzle(difficulty=1):
    """Generate a riddle puzzle."""
    riddles = [
        {
            "q": "I have no mouth but speak Zeus's will.\nI flash and vanish. What am I?",
            "ans": "lightning",
        },
        {
            "q": "The more of me there is,\nthe less you can breathe. What am I?",
            "ans": "storm",
        },
        {
            "q": "Zeus throws me but I am not a weapon.\nI light the sky. What am I?",
            "ans": "bolt",
        },
        {
            "q": "I circle Jupiter forever,\nnever landing. What am I?",
            "ans": "moon",
        },
        {
            "q": "Mortals fear me, clouds birth me.\nI strike once. What am I?",
            "ans": "thunder",
        },
    ]
    
    riddle = random.choice(riddles)
    return Puzzle(PUZZLE_RIDDLE, riddle["q"], riddle["ans"], "One word answer", 20 - difficulty * 2)


def generate_pattern_puzzle(difficulty=1):
    """Generate a pattern puzzle."""
    patterns = [
        {
            "q": "Which comes next?\nO O X O O X O O ___",
            "ans": "X",
        },
        {
            "q": "Fill in the blank:\n2, 4, 8, 16, ___",
            "ans": "32",
        },
        {
            "q": "Fill in the blank:\n1, 1, 2, 3, 5, ___",
            "ans": "8",
        },
        {
            "q": "Which comes next?\nA C E G ___",
            "ans": "I",
        },
        {
            "q": "Fill in the blank:\n100, 50, 25, ___",
            "ans": "12.5",
        },
    ]
    
    pattern = random.choice(patterns)
    return Puzzle(PUZZLE_PATTERN, pattern["q"], pattern["ans"], "", 20 - difficulty * 2)


def generate_puzzle(puzzle_type, difficulty=1):
    """Generate a puzzle of the specified type."""
    if puzzle_type == PUZZLE_MATH:
        return generate_math_puzzle(difficulty)
    elif puzzle_type == PUZZLE_SEQUENCE:
        return generate_sequence_puzzle(difficulty)
    elif puzzle_type == PUZZLE_RIDDLE:
        return generate_riddle_puzzle(difficulty)
    else:
        return generate_pattern_puzzle(difficulty)


def check_answer(puzzle, user_answer):
    """Check if user answer matches puzzle answer."""
    return user_answer.lower() == puzzle.answer


def random_int(a, b):
    """Return random integer between a and b inclusive."""
    return random.randint(a, b)
