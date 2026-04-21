"""Utility functions."""

import random
import math
from constants import *


def random_int(a, b):
    """Return random integer between a and b inclusive."""
    return random.randint(a, b)


def random_float(a, b):
    """Return random float between a and b."""
    return random.uniform(a, b)


def distance(x1, y1, x2, y2):
    """Calculate Euclidean distance between two points."""
    return math.hypot(x2 - x1, y2 - y1)


def wrap_text(text, max_width, font):
    """Split text into lines that fit within max_width."""
    words = text.split(' ')
    lines = []
    current_line = ''
    
    for word in words:
        test_line = current_line + word + ' '
        if font.size(test_line)[0] > max_width and current_line:
            lines.append(current_line.strip())
            current_line = word + ' '
        else:
            current_line = test_line
    
    if current_line:
        lines.append(current_line.strip())
    
    return lines
