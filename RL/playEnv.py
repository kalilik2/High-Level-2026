from gym.envs.registration import register
import gym
from gym.utils.play import play
import pygame

key_mapping = {
    (pygame.K_LEFT,): 3,
    (pygame.K_RIGHT,): 1,
    (pygame.K_DOWN,): 2,
    (pygame.K_UP,): 4,
}

register(
    id='customPacMan-v0',
    entry_point='customPacMan:GridPacMan',
    max_episode_steps=300,
)

env = gym.make('customPacMan-v0', render_mode="rgb_array")

env.reset()

play(env, keys_to_action=key_mapping)
