class GridWorld:
    def __init__(self) -> None:
        self.grid_size = [3, 5]
        self.agent_position = [2, 0]
        self.goal_position = [0, 4]
        self.obstacle_positions = [[1, 1], [1, 2]]

    def action(self,direction:int):
        """
        RIGHT = 0
        LEFT = 1
        UP = 2
        DOWN = 3
        """

        if direction == 0:
            self.next_state = [self.agent_position[0], self.agent_position[1] + 1]

        elif direction == 1:
            self.next_state = [self.agent_position[0], self.agent_position[1] - 1]

        elif direction == 2:
            self.next_state = [self.agent_position[0] - 1, self.agent_position[1]]

        elif direction == 3:
            self.next_state = [self.agent_position[0] + 1, self.agent_position[1]]

        if (
            self.next_state[0] < 0
            or self.next_state[0] >= self.grid_size[0]
            or self.next_state[1] < 0
            or self.next_state[1] >= self.grid_size[1]
        ):
            return self.agent_position, -1, False

        if self.next_state in self.obstacle_positions:
            return self.agent_position, -10, False

        self.agent_position = self.next_state

        if self.agent_position == self.goal_position:
            return self.agent_position, 10, True

        return self.agent_position, -1, False


    def reset(self) -> list[int]:
        self.agent_position = [2, 0]
        return self.agent_position