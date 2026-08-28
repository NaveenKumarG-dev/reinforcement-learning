import random
from environment import GridWorld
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

    def choose_action(self,current_state,epsilon):
        """
        RIGHT = 0
        LEFT = 1
        UP = 2
        DOWN = 3
        """

        q_current = self.q_table[tuple(current_state)]
        direction = [q_current.right,q_current.left,q_current.up,q_current.down]
        random_num = random.random()

        if random_num<epsilon:
            return random.randrange(0,4)
        
        return direction.index(max(direction))

    def update(self, current_state, action, reward, next_state, done):
        q_next = self.q_table[tuple(next_state)]
        q_current = self.q_table[tuple(current_state)]

        if done:
            target = reward
        else:
            max_Q = max([
                q_next.right,
                q_next.left,
                q_next.up,
                q_next.down
            ])

            target = reward + self.discount_factor * max_Q

        if action == 0:
            q_current.right += self.learning_rate * (
                target - q_current.right
            )

        elif action == 1:
            q_current.left += self.learning_rate * (
                target - q_current.left
            )

        elif action == 2:
            q_current.up += self.learning_rate * (
                target - q_current.up
            )

        elif action == 3:
            q_current.down += self.learning_rate * (
                target - q_current.down
            )

    def get_policy(self):
        env = GridWorld()
        
        table = self.q_table

        for i in range(env.grid_size[0]):
            for j in range(env.grid_size[1]):
                if list(table[(i,j)].state) in env.obstacle_positions:
                    print("X",end=" ")
                    continue

                if list(table[(i,j)].state) == env.goal_position:
                    print("G",end=" ")
                    continue
                
                q_values = [table[(i,j)].right,table[(i,j)].left,table[(i,j)].up,table[(i,j)].down]
                index = q_values.index(max(q_values))

                if index == 0:
                    print("➡️",end=" ")
                elif index == 1:
                    print("⬅️",end=" ")
                elif index == 2:
                    print("⬆️",end=" ")
                else:
                    print("⬇️",end=" ")
            print()