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


def test_ten_pin_frame_with_spare_gets_one_fill_ball():
    game = Game()
    for _ in range(9):
        game.roll(3)
        game.roll(4)
    game.roll(6)
    game.roll(4)
    game.roll(5)
    assert game.score() == 78


def test_ten_pin_frame_with_strike_gets_two_fill_balls():
    game = Game()
    for _ in range(9):
        game.roll(3)
        game.roll(4)
    game.roll(10)
    game.roll(5)
    game.roll(3)
    assert game.score() == 81


def test_perfect_game_scores_300():
    game = Game()
    for _ in range(12):
        game.roll(10)
    assert game.score() == 300
