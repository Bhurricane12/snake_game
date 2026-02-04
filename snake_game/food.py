"""Food spawning logic."""

import random
from .config import GRID_WIDTH, GRID_HEIGHT


class Food:
    """Spawnable food that the snake eats."""

    def __init__(self, snake_body: list):
        self.position = self._spawn(snake_body)

    def _spawn(self, snake_body: list) -> tuple:
        """Pick a random cell not occupied by the snake."""
        while True:
            pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if pos not in snake_body:
                return pos

    def respawn(self, snake_body: list):
        """Move food to a new valid position."""
        self.position = self._spawn(snake_body)

    def eaten_by(self, head: tuple) -> bool:
        """True if the given head position is on the food."""
        return head == self.position
