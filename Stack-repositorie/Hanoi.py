
from exceptions import StackEmptyError
from stack import Stack
from tower import Tower
from game import HanoiGame


def main() -> None:
    game = HanoiGame(3)
    game.solve()


if __name__ == "__main__":
    main()