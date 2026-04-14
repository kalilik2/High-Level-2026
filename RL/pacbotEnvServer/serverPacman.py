from typing import Any, Tuple
import gym
from gym import spaces
import numpy as np
import asyncio
from websockets.exceptions import ConnectionClosedError
from serverMessage import *

from pacmanClient import PacmanClient

D_MESSAGES: list[bytes] = [b'w', b'a', b's', b'd', b'.']

class ServerPacman(gym.Env):
    def __init__(self):

        self.last_score = 0

        self.client = PacmanClient('ws://localhost:3002')
        try:
            self.loop = asyncio.get_event_loop()
        except RuntimeError:
            self.loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self.loop)
            
        self.loop = asyncio.get_event_loop()
        self.loop.run_until_complete(self.client.connect())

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
        self.loop.run_until_complete(self.client.disconnect())
        self.loop.run_until_complete(self.client.connect())
        self.client.connection.send(b'R')
        self.client.connection.send(b'P')
        return self._get_obs()

    def step(self, action: Any) -> Tuple[Any | float | bool | dict]:
        """message = self.client.connection.recv()

        # Convert the message to bytes, if necessary
        messageBytes: bytes
        if isinstance(message, bytes):
            messageBytes = message  # type: ignore
        else:
            messageBytes = message.encode('ascii')  # type: ignore

        # Update the state, given this message from the server
        self.client.state.update(messageBytes)
        while self.client.state.writeServerBuf:
            response: bytes = self.client.state.writeServerBuf.popleft().getBytes()
            self.client.connection.send(response)"""
        # Take an action and return the result
        if action < 5 and action >= 0:
            server_message = ServerMessage(D_MESSAGES[action], 4).getBytes()
            self.client.connection.send(server_message)
        
        # Wait for a response from the server
        try:
            self.loop.run_until_complete(self.client.receiveLoop())
            observation = self._get_obs()
            reward = self._get_reward()
            done = self.client.state.currLives <= 0
            return observation, reward, done
        except ConnectionClosedError:
            self.client.state.setConnectionStatus(False)
            return None, 0, True

    def _get_obs(self):
        ghosts = self.client.state.ghosts
        return {
            "pacbot_position": np.array([self.client.state.pacmanLoc.col,self.client.state.pacmanLoc.row]),
            "red_ghost_position": np.array([ghosts[0].location.col,ghosts[0].location.row]),
            "pink_ghost_position": np.array([ghosts[1].location.col,ghosts[1].location.row]),
            "blue_ghost_position": np.array([ghosts[2].location.col,ghosts[2].location.row]),
            "orange_ghost_position": np.array([ghosts[3].location.col,ghosts[3].location.row]),
            "red_ghost_frightened": ghosts[0].isFrightened(),
            "pink_ghost_frightened": ghosts[1].isFrightened(),
            "blue_ghost_frightened": ghosts[2].isFrightened(),
            "orange_ghost_frightened": ghosts[3].isFrightened(),
            "cherry_on": self.client.state.fruitSteps > 0
        }

    def _get_reward(self):
        new_score = self.client.state.currScore
        reward = new_score - self.last_score
        self.last_score = new_score
        return reward

    def close(self):
        # Close the environment and clean up resources
        self.loop.run_until_complete(self.client.disconnect())
        self.loop.close()