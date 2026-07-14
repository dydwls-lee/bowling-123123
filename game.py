PINS_IN_FRAME = 10
NUMBER_OF_FRAMES = 10


class Game:
    def __init__(self):
        self._rolls = []

    def roll(self, pins: int) -> None:
        self._rolls.append(pins)

    def score(self) -> int:
        total = 0
        i = 0
        for _ in range(NUMBER_OF_FRAMES):
            if self._rolls[i] == PINS_IN_FRAME:
                total += PINS_IN_FRAME + self._rolls[i + 1] + self._rolls[i + 2]
                i += 1
                continue
            first, second = self._rolls[i], self._rolls[i + 1]
            if first + second == PINS_IN_FRAME:
                total += PINS_IN_FRAME + self._rolls[i + 2]
            else:
                total += first + second
            i += 2
        return total
