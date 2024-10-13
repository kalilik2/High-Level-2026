from gymnasium.envs.registration import register
from env import ServerPacman
import gymnasium as gym
import time

register(
    id='customPacMan-v1',
    entry_point='env:ServerPacman',
    max_episode_steps=300,
)

env = gym.make('customPacMan-v1', render_mode="human")

tick_rate = 2
timer = time.time()

env.reset()

is_done = False
while not is_done:        
    if time.time() - timer >= 1/tick_rate:
        # Loop until game ends
        action = env.action_space.sample()
        new_space, reward, is_done, trunc, info = env.step(action)
        timer = time.time()
    
    env.render()
env.close()