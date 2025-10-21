import enum

class Event(enum.Enum):
    GAME = 0
    MAIN = 1
    PAUSE = 2
    RESUME = 2
    CONTINUE = -1
    EXIT_GAME = -2
