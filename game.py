class Game:
    def __init__(self):
        self._rolls = []

    def roll(self, pins: int) -> None:
        self._rolls.append(pins)

    def score(self) -> int:
        total = 0
        i = 0
        while i < len(self._rolls):
            first, second = self._rolls[i], self._rolls[i + 1]
            if first + second == 10:
                total += 10 + self._rolls[i + 2]
            else:
                total += first + second
            i += 2
        return total
