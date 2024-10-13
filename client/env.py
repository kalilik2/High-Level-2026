import enum
from typing import Any, Tuple
import gymnasium as gym
from gymnasium import spaces
import numpy as np
import os
import gameState
import typing

import ctypes
import pygame

from walls import get

pygame.init()

class Display:
    SCALE = 20
    ROWS = 31
    COLS = 28

    class Shape(enum.Enum):
        CIRCLE = 0
        SQUARE = 1

    def __init__(self):
        size = (Display.SCALE * Display.COLS, Display.SCALE * Display.ROWS)
        self.window = pygame.display.set_mode(size)
        self.canvas = pygame.surface.Surface(size)

    def drawItem(self, canvas: pygame.Surface, color: typing.Tuple[float], position: typing.Tuple[int], shape: Shape, scale = 1):
        row, col = position
        x, y = col * Display.SCALE, row * Display.SCALE
        width = height = Display.SCALE * scale
        centerX, centerY = x + Display.SCALE/2, y + Display.SCALE/2
        if shape == Display.Shape.CIRCLE:
            pygame.draw.circle(canvas, color, (centerX, centerY), Display.SCALE/2 * scale)
        if shape == Display.Shape.SQUARE:
            pygame.draw.rect(canvas, color, pygame.rect.Rect(centerX - width/2, centerY - height/2, width, height))

    def drawItems(self, canvas: pygame.surface.Surface, state: gameState.GameState):
        for row in range(Display.ROWS):
            for col in range(Display.COLS):
                pos = (row, col)
                config = None

                if state.wallAt(*pos):
                    config = (0, 0, 150), 1, Display.Shape.SQUARE
                if state.pelletAt(*pos):
                    config = (100, 100, 100), 0.25, Display.Shape.CIRCLE
                if state.superPelletAt(*pos):
                    config = (255, 255, 255), 0.5, Display.Shape.CIRCLE
                if state.fruitAt(*pos):
                    config = (255, 0, 0), 0.5, Display.Shape.CIRCLE
                
                if config is None:
                    continue

                color, scale, shape = config
                self.drawItem(canvas, color, pos, shape, scale)

    def drawEntities(self, canvas: pygame.surface.Surface, state: gameState.GameState):
        ghostColors = (
            (255, 0, 0),
            (255, 100, 100),
            (100, 100, 255),
            (255, 100, 0)
        )

        freightened = (0, 0, 255)

        for ghost in state.ghosts:
            color = None
            pos = ghost.location.row, ghost.location.col
            if ghost.isFrightened():
                color = freightened
            else:
                color = ghostColors[ghost.color]
            self.drawItem(canvas, color, pos, Display.Shape.CIRCLE, 1)

        pos = state.pacmanLoc.row, state.pacmanLoc.col
        color = (255, 255, 0)
        self.drawItem(canvas, color, pos, Display.Shape.CIRCLE, 1)

    def render(self, state):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        self.canvas.fill((0, 0, 0))

        self.drawItems(self.canvas, state)
        self.drawEntities(self.canvas, state)

        self.window.blit(self.canvas, (0, 0))
        pygame.display.update()


class ServerPacman(gym.Env):
    class Actions(enum.Enum):
        UP=0
        RIGHT=1
        LEFT=2
        DOWN=3
        STEP=4

    metadata = {"render_modes": ["human"], "render_fps": 60}
    def __init__(self, render_mode):
        if render_mode == 'human':
            self.display = Display()

        self.last_score = 0

        self.state = gameState.GameState()

        self.dll = ctypes.WinDLL(os.path.join(os.path.abspath(os.path.dirname(__file__)), "..", "server", "build", "Game.dll"))

        self.reset_func = ctypes.WINFUNCTYPE(ctypes.c_void_p)(("Reset", self.dll),)
        self.update_func = ctypes.WINFUNCTYPE(ctypes.c_void_p)(("Update", self.dll),)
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
    def reset(self, *args, **kwargs) -> Tuple[Any, dict]:
        self.reset_func()
        return self._get_obs()

    def step(self, action: Any) -> Tuple[Any | float | bool | dict]:
        # Take an action and return the result
        # if action < 5 and action >= 0:
        #     server_message = ServerMessage(D_MESSAGES[action], 4).getBytes()
        #     self.client.connection.send(server_message)
        
        # Wait for a response from the server
        if action == ServerPacman.Actions.STEP.value:
            self.update_func()
        else:
            message = None
            if action == ServerPacman.Actions.UP.value:
                message = b"w"
            if action == ServerPacman.Actions.LEFT.value:
                message = b"a"
            if action == ServerPacman.Actions.RIGHT.value:
                message = b"d"
            if action == ServerPacman.Actions.DOWN.value:
                message = b"s"

            byte_data = (ctypes.c_byte * len(message))
            byte_pointer = byte_data(*message)

            self.step_func(byte_pointer, len(message))

        observation = self._get_obs()
        reward = self._get_reward()
        done = self.state.currLives <= 0
        return observation, reward, done,False , {}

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
            "cherry_on": self.state.fruitSteps > 0,
        }

    def _get_reward(self):
        new_score = self.state.currScore
        reward = new_score - self.last_score
        self.last_score = new_score
        return reward
    
    def render(self):
        self.display.render(self.state)

    def close(self):
        # Close the environment and clean up resources
        self.reset_func()