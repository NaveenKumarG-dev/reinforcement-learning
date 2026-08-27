import random

class RandomAgent:

    def choose_action(self) -> int:
        return random.choice([0, 1, 2, 3])


class QTable:

    def __init__(self,current_state) -> None:
        self.state = current_state
        self.right = 0
        self.left = 0
        self.up = 0
        self.down = 0

class QLearningAgent:

    def __init__(self) -> None:
        self.learning_rate = 0.1
        self.discount_factor = 0.9
        self.q_table = {}

        for i in range(3):
            for j in range(5):
                self.q_table[(i, j)] = QTable((i, j))

    def choose_action(self,current_state):
        """
        RIGHT = 0
        LEFT = 1
        UP = 2
        DOWN = 3
        """

        q_value = self.q_table[(current_state)]

        direction = [q_value.right,q_value.left,q_value.up,q_value.down]

        return direction.index(max(direction))
