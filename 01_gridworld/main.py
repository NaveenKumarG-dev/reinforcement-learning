from environment import GridWorld
from agent import RandomAgent,QLearningAgent

env = GridWorld()
agent = QLearningAgent()

episodes_data = []
successful_episodes = 0

epsilon = 1.0
epsilon_decay = 0.995
epsilon_min = 0.01
max_steps = 100
episodes = 1000

for episode in range(1,episodes+1):
    done = False
    steps = 0
    total_reward = 0
    state = env.reset()
    
    while not done and steps<max_steps:
        steps+=1
        action = agent.choose_action(state,epsilon)
        next_state, reward, done = env.action(action)
        total_reward+=reward

        agent.update(
            current_state=state,
            action=action,
            reward=reward,
            next_state=next_state,
            done=done
        )

        state = next_state
    epsilon = max(epsilon_min, epsilon * epsilon_decay)

    if state == env.goal_position:
        successful_episodes += 1

    episode_data = {
        'episode' : episode,
        'steps' : steps,
        'reward' : total_reward
    }

    episodes_data.append(episode_data)

print("="*30)
print("QLearning Agent")
print("="*30)
print("Training Completed")
print("Final Epsilon:",epsilon)

total_steps = 0
total_rewards = 0

for episode_data in episodes_data:
    total_steps+=episode_data['steps']
    total_rewards+=episode_data['reward']

print("Average Steps:",total_steps/episodes)
print("Average Reward:",total_rewards/episodes)
print("Success Rate:", successful_episodes / episodes *100, "%")
print("="*30)

print("State | Right | Left | Up | Down")
for row in list(agent.q_table.values()):
    print(f"{row.state} | {row.right:.2f} | {row.left:.2f} | {row.up:.2f} | {row.down:.2f}")


random_agent = RandomAgent()


total_rewards = 0
successful_episodes = 0
total_steps = 0
for episode in range(1, episodes+1):

    env.reset() 
    done = False
    steps=0
    
    while not done and max_steps>steps:
        action = random_agent.choose_action()
        current_state,reward,done = env.action(action)
        steps+=1
        total_rewards+=reward
        if done:
            successful_episodes+=1

    total_steps+=steps

print("="*30)
print("Random Agent")
print("="*30)
print("Average Steps:",total_steps/episodes)
print("Average Reward:",total_rewards/episodes)
print("Success Rate:", successful_episodes / episodes *100, "%")
print("="*30)
    
