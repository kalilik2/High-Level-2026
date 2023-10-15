from gym.envs.registration import register
from customPacMan import GridPacMan
import gym

register(
    id='customPacMan-v0',
    entry_point='customPacMan:GridPacMan',
    max_episode_steps=300,
)

env = gym.make('customPacMan-v0', render_mode="human")

env.reset()

is_done = False
while not is_done:                        # Loop until game ends
    action = env.action_space.sample()
    new_space, reward, is_done, state, info = env.step(action)
    env.render()
env.close()   