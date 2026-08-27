class GridWorld:
    def __init__(self) -> None:
        self.grid_size = [3, 5]
        self.agent_position = [2, 0]
        self.goal_position = [0, 4]
        self.obstacle_positions = [[1, 1], [1, 2]]

    def action(self, direction) -> None:
        """
        RIGHT = 0
        LEFT = 1
        UP = 2
        DOWN = 3
        """

        row, column = self.agent_position
        

        if direction == 0:
            if column < self.grid_size[1] - 1:
                self.agent_position[1] += 1

        elif direction == 1:
            if column > 0:
                self.agent_position[1] -= 1

        elif direction == 2:
            if row > 0:
                self.agent_position[0] -= 1

        elif direction == 3:
            if row < self.grid_size[0] - 1:
                self.agent_position[0] += 1
        else:
            pass