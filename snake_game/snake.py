"""Snake entity and movement logic."""

from .config import GRID_WIDTH, GRID_HEIGHT, INITIAL_SNAKE_LENGTH


class Snake:
    """The player-controlled snake."""

    def __init__(self):
        self.reset()

    def reset(self):
        """Reset snake to starting position and length."""
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.body = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ][:INITIAL_SNAKE_LENGTH]
        self.direction = (1, 0)  # right

    @property
    def head(self):
        return self.body[0]

    def move(self, grow: bool = False):
        """Move snake one cell in current direction."""
        hx, hy = self.head
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)
        self.body.insert(0, new_head)
        if not grow:
            self.body.pop()

    def set_direction(self, dx: int, dy: int):
        """Set direction (no 180° turns)."""
        if self.direction[0] != -dx or self.direction[1] != -dy:
            self.direction = (dx, dy)

    def hit_wall(self) -> bool:
        """True if head is outside the grid."""
        x, y = self.head
        return x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT

    def hit_self(self) -> bool:
        """True if head overlaps any body segment."""
        return self.head in self.body[1:]
