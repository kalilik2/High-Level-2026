from gymnasium.envs.registration import register
from realisticEnv import RealisticPacman
import gymnasium as gym

register(
    id='realisticPacman',
    entry_point='realisticEnv:RealisticPacman',
    max_episode_steps=300,
)

env = gym.make('realisticPacman', render_mode="human")

env.reset()

is_done = False
while not is_done:                        # Loop until game ends
    action = env.action_space.sample()
    new_space, reward, is_done, state, info = env.step(action)
    env.render()
env.close()