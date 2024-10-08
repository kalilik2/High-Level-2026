from typing import Any, Tuple
import gym
from gym import spaces
import numpy as np
import os
import gameState

import ctypes

class ServerPacman(gym.Env):
    def __init__(self):

        self.last_score = 0

        self.state = gameState.GameState()

        self.dll = ctypes.WinDLL(os.path.join("..", "server", "build", "Game.dll"))

        self.reset_func = ctypes.WINFUNCTYPE(ctypes.c_void_p)(("Reset", self.dll),)
        self.step_func = ctypes.WINFUNCTYPE(ctypes.c_void_p, ctypes.POINTER(ctypes.c_byte), ctypes.c_int)(("Step", self.dll),)
        self.obs_func = ctypes.WINFUNCTYPE(ctypes.POINTER(ctypes.c_byte))(("Obs", self.dll),)


        self.observation_space = spaces.Dict(
            {
                "pacbot_position": spaces.Box(0, 30, shape=(2,), dtype=int),
                "pink_ghost_position": spaces.Box(0, 30, shape=(2,), dtype=int),
                "blue_ghost_position": spaces.Box(0, 30, shape=(2,), dtype=int),
                "orange_ghost_position": spaces.Box(0, 30, shape=(2,), dtype=int),
                "red_ghost_position": spaces.Box(0, 30, shape=(2,), dtype=int),
                "pink_ghost_frightened": spaces.Discrete(2),
                "blue_ghost_frightened": spaces.Discrete(2),
                "orange_ghost_frightened": spaces.Discrete(2),
                "red_ghost_frightened": spaces.Discrete(2),
                "cherry_on": spaces.Discrete(2)
            }
        )

        self.action_space = spaces.Discrete(5)
    
    def reset(self) -> Tuple[Any, dict]:
        self.reset_func()
        return self._get_obs()

    def step(self, action: Any) -> Tuple[Any | float | bool | dict]:
        # Take an action and return the result
        # if action < 5 and action >= 0:
        #     server_message = ServerMessage(D_MESSAGES[action], 4).getBytes()
        #     self.client.connection.send(server_message)
        
        # Wait for a response from the server
        message = b"a"
        byte_data = (ctypes.c_byte * len(message))
        byte_pointer = byte_data(*message)

        self.step_func(byte_pointer, len(message))
        observation = self._get_obs()
        reward = self._get_reward()
        done = self.state.currLives <= 0
        return observation, reward, done

    def _get_obs(self):
        self.state.update(ctypes.cast(self.obs_func(), ctypes.POINTER(ctypes.c_byte * 159)).contents)
        ghosts = self.state.ghosts
        return {
            "pacbot_position": np.array([self.state.pacmanLoc.col,self.state.pacmanLoc.row]),
            "red_ghost_position": np.array([ghosts[0].location.col,ghosts[0].location.row]),
            "pink_ghost_position": np.array([ghosts[1].location.col,ghosts[1].location.row]),
            "blue_ghost_position": np.array([ghosts[2].location.col,ghosts[2].location.row]),
            "orange_ghost_position": np.array([ghosts[3].location.col,ghosts[3].location.row]),
            "red_ghost_frightened": ghosts[0].isFrightened(),
            "pink_ghost_frightened": ghosts[1].isFrightened(),
            "blue_ghost_frightened": ghosts[2].isFrightened(),
            "orange_ghost_frightened": ghosts[3].isFrightened(),
            "cherry_on": self.state.fruitSteps > 0
        }

    def _get_reward(self):
        new_score = self.state.currScore
        reward = new_score - self.last_score
        self.last_score = new_score
        return reward

    def close(self):
        # Close the environment and clean up resources
        self.reset_func()