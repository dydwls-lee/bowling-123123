from game import Game


def test_game_can_be_instantiated():
    game = Game()
    assert game is not None
