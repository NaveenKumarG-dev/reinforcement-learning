
from environment import GridWorld

env = GridWorld()

print(env.agent_position)

env.action(0)
print(env.agent_position)

env.action(1)
print(env.agent_position)

env.action(2)
print(env.agent_position)

env.action(3)
print(env.agent_position)
