from game import Game


def test_game_can_be_instantiated():
    game = Game()
    assert game is not None


def test_gutter_game_scores_zero():
    game = Game()
    for _ in range(20):
        game.roll(0)
    assert game.score() == 0


def test_one_spare_followed_by_normal_rolls():
    game = Game()
    game.roll(5)
    game.roll(5)
    game.roll(3)
    game.roll(4)
    for _ in range(16):
        game.roll(0)
    assert game.score() == 20


def test_one_strike_followed_by_normal_rolls():
    game = Game()
    game.roll(10)
    game.roll(3)
    game.roll(4)
    for _ in range(16):
        game.roll(0)
    assert game.score() == 24


def test_two_consecutive_strikes_followed_by_normal_rolls():
    game = Game()
    game.roll(10)
    game.roll(10)
    game.roll(3)
    game.roll(4)
    for _ in range(14):
        game.roll(0)
    assert game.score() == 47


def test_spare_followed_by_strike():
    game = Game()
    game.roll(5)
    game.roll(5)
    game.roll(10)
    game.roll(3)
    game.roll(4)
    for _ in range(14):
        game.roll(0)
    assert game.score() == 44
