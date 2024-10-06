import gymnasium as gym
import pygame
import numpy as np

class RealisticPacman(gym.Env):

    def __init__(self, render_mode = None) -> None:
        pass

    def _get_obs(self):
        return {}
    
    def _get_info(self):
        return {}
    
    def reset(self, seed = None, options = None):
        pass

    def step(self,action):
        observation = self._get_obs()
        info = self._get_info()
        reward = 0
        terminated = False
        return observation, reward, terminated, False, info

    def _execute_actions(self, action_list):
        pass

    def render(self):
        pass

if __name__ == "__main__":
    print("testing realistic pacman class internally")