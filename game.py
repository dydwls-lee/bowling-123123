class Game:
    def __init__(self):
        self._rolls = []

    def roll(self, pins: int) -> None:
        self._rolls.append(pins)

    def score(self) -> int:
        return sum(self._rolls)
