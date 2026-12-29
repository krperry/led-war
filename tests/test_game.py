"""The rules of War and War of Wits, and the table."""
from collections import deque

import pygame
import pytest
from helpers import heard, make_app, run_for

from cards import cards
from game import READY, WARRING, War, Wits
from main import App
from players import OVER


def ready(*hands, **how):
    game = War("ABCD"[:len(hands)], 1, **how)
    game.hands = [deque(cards(h)) for h in hands]
    game.seen = {game.key()}
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


@pytest.mark.parametrize("count, each", ((2, (26, 26)), (3, (18, 17, 17)),
                                         (4, (13,) * 4)))
def test_the_deal(count, each):
    assert tuple(map(len, War("ABCD"[:count], 3).hands)) == each


def test_a_battle_and_the_order_of_the_cards():
    game = ready("9S 2S 3S", "KH 4H")
    game.next()
    assert list(game.hands[1]) == cards("4H KH 9S")      # winner's first
    game = ready("AS 2S", "KH 4H")
    game.next()
    assert list(game.hands[0]) == cards("2S AS KH")      # aces are high


def test_a_war():
    game = ready("9S 2S KS 5S", "9H 3H QH 6H")
    game.next()
    assert game.state == WARRING and game.battles == 1
    assert kinds(game) == ["battle", "shown", "war"]
    game.next()
    assert list(game.hands[0]) == cards("5S 9S KS 2S 9H QH 3H")
    assert game.wars == 1 and game.state == READY


def test_war_after_war():
    game = ready("9S 2S KS 5S 7S 4C", "9H 3H KH 6H 8H 4D")
    game.next()
    game.next()
    assert game.state == WARRING and game.depth == 2
    game.next()
    assert len(game.hands[1]) == 11 and game.longest == 2


def test_too_few_cards_for_a_war():
    game = ready("9S KS", "9H 3H QH 6H", down=3)     # the last one counts
    game.next()
    game.next()
    assert len(game.hands[0]) == 6 and game.state == OVER
    game = ready("9S", "9H 3H QH")                   # none left: lost
    game.next()
    game.next()
    assert game.state == OVER and ("game over", 1, "") in game.events
    game = ready("9S", "9H")                         # none for both
    game.next()
    assert game.state == OVER
    assert ("game over", None, "nobody can go on") in game.events
    assert len(game.all_cards()) == 2


def test_two_of_three_cannot_go_on():
    game = ready("9S", "9H", "2D 3D")
    game.next()
    assert game.state == READY and len(game.all_cards()) == 4


def test_only_the_equal_ones_go_to_war():
    game = ready("9S 2S KS", "9H 3H QH", "4D 5D")
    game.next()
    assert game.fighting == [0, 1]
    game.next()
    assert len(game.hands[0]) == 7 and len(game.hands[2]) == 1


def test_the_same_cards_come_back():
    game = ready("9S 2S 3S", "KH 4H")
    game.seen.add((tuple(cards("2S 3S")), tuple(cards("4H KH 9S"))))
    game.next()
    assert game.state == OVER
    assert game.events[-1] == ("game over", None,
                               "the same cards came back")


@pytest.mark.parametrize("count, down, lowest", (
    (2, 1, 2), (2, 3, 2), (3, 1, 7), (4, 2, 2)))
def test_whole_games_end_and_keep_all_cards(count, down, lowest):
    for seed in range(25):
        game = War("ABCD"[:count], seed, 1, down, lowest)
        for _ in range(20000):
            if not game.next():
                break
            assert len(set(game.all_cards())) == game.size
        assert game.state == OVER


def test_the_limit():
    game = War("AB", 2, limit=50)
    while game.next():
        pass
    assert game.battles <= 50


def test_steps_and_playing_by_itself_are_the_same():
    first, second = War("AB", 7), War("AB", 7, 0.02)
    while first.next():
        pass
    second.set_auto(True)
    while second.state != OVER:
        second.update(0.05)
    assert (first.battles, first.wars, first.hands) == (
        second.battles, second.wars, second.hands)


# ---- War of Wits ---------------------------------------------------------
def test_wits():
    game = Wits(1)
    game.choose = lambda: 5
    worth = game.stake[0]
    assert not game.bid(14)
    game.bid(5)                                  # equal: the prize stays
    assert game.points == [0, 0] and len(game.stake) == 2
    worth += game.stake[1]
    game.choose = lambda: 4
    game.bid(6)
    assert game.points == [worth, 0] and len(game.stake) == 1
    assert not game.bid(6)                       # only once


@pytest.mark.parametrize("level", (0, 1, 2))
def test_whole_games_of_wits(level):
    for seed in range(3):
        game = Wits(seed, level)
        while game.state != OVER:
            game.bid(game.hands[0][0])
        assert sum(game.points) <= 91 and not game.hands[1]


def test_the_computer_thinks():
    """Against one that always bids the value of the prize."""
    total = [0, 0, 0]
    for level in (0, 1, 2):
        for seed in range(12):
            game = Wits(seed, level)
            while game.state != OVER:
                want = sum(game.stake)
                game.bid(min(game.hands[0], key=lambda c: abs(c - want)))
            total[level] += game.points[1] - game.points[0]
    assert total[0] < total[1] and total[0] < total[2]


# ---- at the table --------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.set_option("Game type", "extended")
    app.actions()[line]()
    run_for(app, 3, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 4
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


def test_a_game_by_ear(app):
    app.start_play("War", 6)
    run_for(app, 1, 0.05)
    g = app.game
    for _ in range(3000):
        app.key(pygame.K_RETURN)
        app.update(1)
        if g.state == OVER:
            break
        if g.state == WARRING:
            app.key(pygame.K_t)
            down = [c for p in g.table for c in p.down]
            assert not [c for c in down if c.name in app.spoken[-1]]
            app.draw()
    app.update(1)
    assert g.state == OVER and "after" in app.spoken[-1]
    assert heard(app, "battle") and heard(app, "war")


def test_by_itself_and_stop(app):
    app.start_play("War", 6)
    run_for(app, 1, 0.05)
    app.key(pygame.K_a)
    run_for(app, 9, 0.05)
    battles = app.game.battles
    assert battles >= 2 and "You" in app.spoken[-1]
    app.key(pygame.K_a)
    run_for(app, 9, 0.05)
    assert app.game.battles - battles <= 1


def test_ten_battles_at_once(app):
    app.start_play("War", 6)
    run_for(app, 1, 0.05)
    app.key(pygame.K_j)
    run_for(app, 1, 0.05)
    assert app.game.battles == 10 and "10 battles" in app.spoken[-1]


def test_wits_by_ear(app):
    app.set_option("Game type", "extended")
    app.start_play("War of Wits", 6)
    while app.game.state != OVER:
        run_for(app, 1, 0.05)
        assert "Prize" in app.spoken[-1]
        app.key(pygame.K_RIGHT)
        app.draw()
        app.key(pygame.K_RETURN)
    run_for(app, 2, 0.05)
    assert "win" in app.spoken[-1]


def test_the_drill(app):
    app.start_play("Which card is higher?", 3)
    while app.game.state != OVER:
        app.key(pygame.K_2 if app.game.pair[1] > app.game.pair[0]
                else pygame.K_1)
    assert app.game.right == app.game.ROUNDS
