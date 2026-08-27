from environment import GridWorld
from agent import RandomAgent,QLearningAgent

env = GridWorld()
agent = RandomAgent()

episodes_data = []
successful_episodes = 0

for episode in range(1,101):
    done = False
    steps = 0
    total_reward = 0
    state = env.reset()
    
    while not done:
        steps+=1
        action = agent.choose_action()
        state, reward, done = env.action(action)
        total_reward+=reward
    if state == env.goal_position:
        successful_episodes += 1

    episode_data = {
        'episode' : episode,
        'steps' : steps,
        'reward' : total_reward
    }

    episodes_data.append(episode_data)

total_steps = 0
total_rewards = 0

for episode_data in episodes_data:
    total_steps+=episode_data['steps']
    total_rewards+=episode_data['reward']

print("Average Steps:",total_steps/100)
print("Average Reward:",total_rewards/100)
print("Success Rate:", successful_episodes / 100 * 100, "%")

agent = QLearningAgent()

agent.update(
    current_state=(2, 0),
    action=0,
    reward=-1,
    next_state=(2, 1)
)

print(agent.q_table[(2, 0)].right)