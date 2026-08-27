from environment import GridWorld
from agent import RandomAgent

env = GridWorld()
agent = RandomAgent()

state = env.reset()
done = False

while not done:
    action = agent.choose_action()

    state, reward, done = env.action(action)

    print("Position:", state)
    print("Action:", action)
    print("Reward:", reward)
    print("Done:", done)
    print("=" * 20)