import gym
from gym import spaces
import pygame
import numpy as np

class GridPacMan(gym.Env):
    I = 1 #wall
    o = 2 #pellet
    e = 3 #unreachable
    O = 4 #powerpoint
    n = 5 #untouchable
    P = 6 #pacbot
    v = 7 #visited
    mapping =  np.rot90([[I,I,I,I,I,I,I,I,I,I,I,I,e,e,e,I,I,I,e,e,e,I,I,I,I,I,I,I,I,I,I], 
                [I,o,o,o,o,I,I,O,o,o,o,I,e,e,e,I,v,I,e,e,e,I,o,o,o,o,o,O,o,o,I],
                [I,o,I,I,o,I,I,o,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,o,o,o,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,I,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,I,I,I,o,I,I,I,I,I,v,I,I,I,I,I,o,I,I,o,I,I,I,o,I], 
                [I,o,I,I,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,I],
                [I,o,I,I,I,I,I,o,I,I,o,I,I,I,I,I,v,I,I,I,I,I,I,I,I,o,I,I,I,o,I],
                [I,o,I,I,I,I,I,o,I,I,o,I,I,I,I,I,v,I,I,I,I,I,I,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,o,o,o,I,I,o,v,v,v,v,v,v,v,v,v,I,I,o,o,o,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,o,I,I,o,I,I,v,I,I,I,I,I,v,I,I,o,I,I,o,I,I,I,o,I], 
                [I,o,I,I,o,I,I,o,I,I,o,I,I,v,I,n,n,n,I,v,I,I,o,I,I,o,I,I,I,o,I],
                [I,o,o,o,o,I,I,o,o,o,o,I,I,v,I,n,n,n,I,v,v,v,o,I,I,o,o,o,o,o,I],
                [I,o,I,I,I,I,I,v,I,I,I,I,I,v,I,n,n,n,n,v,I,I,I,I,I,o,I,I,I,I,I],
                [I,o,I,I,I,I,I,v,I,I,I,I,I,v,I,n,n,n,n,v,I,I,I,I,I,o,I,I,I,I,I],
                [I,o,o,o,o,I,I,o,o,o,o,I,I,v,I,n,n,n,I,v,v,v,o,I,I,o,o,o,o,o,I], 
                [I,o,I,I,o,I,I,o,I,I,o,I,I,v,I,n,n,n,I,v,I,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,o,I,I,o,I,I,v,I,I,I,I,I,v,I,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,o,o,o,I,I,o,v,v,v,v,v,v,v,v,v,I,I,o,o,o,o,I,I,I,o,I],
                [I,o,I,I,I,I,I,o,I,I,o,I,I,I,I,I,v,I,I,I,I,I,I,I,I,o,I,I,I,o,I],
                [I,o,I,I,I,I,I,o,I,I,o,I,I,I,I,I,v,I,I,I,I,I,I,I,I,o,I,I,I,o,I], 
                [I,o,I,I,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,o,I],
                [I,o,I,I,o,I,I,I,I,I,o,I,I,I,I,I,v,I,I,I,I,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,I,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,o,o,o,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I],
                [I,o,I,I,o,I,I,o,I,I,o,I,e,e,e,I,v,I,e,e,e,I,o,I,I,o,I,I,I,o,I], 
                [I,o,o,o,o,I,I,O,o,o,o,I,e,e,e,I,v,I,e,e,e,I,o,o,o,o,o,O,o,o,I],
                [I,I,I,I,I,I,I,I,I,I,I,I,e,e,e,I,I,I,e,e,e,I,I,I,I,I,I,I,I,I,I]], k=2)
    
    metadata = {"render_modes": ["human", "rgb_array"], "render_fps": 4}

    def __init__(self, render_mode=None) -> None:
        self.width = len(GridPacMan.mapping) #width is larger
        self.height = len(GridPacMan.mapping[0])
        self.window_width = self.width * 20
        self.window_height = self.height * 20

        self.observation_space = spaces.Dict(
            {
                "agent": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "target": spaces.Box(0, self.width - 1, shape=(2,), dtype=int)
            }
        )

        self.action_space = spaces.Discrete(4)

        self._action_to_direction = {
            0: np.array([1, 0]),
            1: np.array([0, 1]),
            2: np.array([-1, 0]),
            3: np.array([0, -1]),
        }

        assert render_mode is None or render_mode in self.metadata["render_modes"]
        self.render_mode = render_mode

        self.window = None
        self.clock = None

    def _get_obs(self):
        return {"agent": self._agent_location, "target": self._target_location}
    
    def _get_info(self):
        return {"distance": np.linalg.norm(np.subtract(self._agent_location,self._target_location), ord=1)}
    
    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        self._agent_location = (15, 10)

        self._target_location = self._agent_location
        while np.array_equal(self._target_location, self._agent_location):
            self._target_location = (
                self.np_random.integers(0,self.width, dtype=int),
                self.np_random.integers(0,self.height, dtype=int)
            )

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == "human":
            self._render_frame()

        return observation, info
    
    def step(self, action):
        direction = self._action_to_direction[action]

        new_pos = self._agent_location + direction
        print(new_pos)
        if(new_pos[0] <= self.width -1 and new_pos[0] >= 0 and new_pos[1] <= self.height -1 and new_pos[1] >= 0):
            if (GridPacMan.mapping[new_pos[0],new_pos[1]] == GridPacMan.o):
                GridPacMan.mapping[new_pos[0],new_pos[1]] = GridPacMan.v
                self._agent_location = new_pos
            if (GridPacMan.mapping[new_pos[0],new_pos[1]] == GridPacMan.O or GridPacMan.mapping[new_pos[0],new_pos[1]] == GridPacMan.v):
                self._agent_location = new_pos

        terminated = np.array_equal(self._agent_location, self._target_location)
        reward = 1 if terminated else 0  # Binary sparse rewards
        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == "human":
            self._render_frame()

        return observation, reward, terminated, False, info
    
    def render(self):
        if self.render_mode == "rgb_array":
            return self._render_frame()
        
    def _render_frame(self):
        if self.window is None and self.render_mode == "human":
            pygame.init()
            pygame.display.init()
            self.window = pygame.display.set_mode((self.window_width, self.window_height))
        if self.clock is None and self.render_mode == "human":
            self.clock = pygame.time.Clock()

        canvas = pygame.Surface((self.window_width, self.window_height))
        canvas.fill((0,0,0))
        pix_square_size = (
            self.window_width / self.width,
            self.window_height / self.height
        )

        for i in range(0,self.width):
            for j in range(0,self.height):
                match GridPacMan.mapping[i][j]:
                    case GridPacMan.I:
                        pygame.draw.rect(
                            canvas,
                            (31, 35, 105),
                            pygame.Rect(
                                (pix_square_size[1] * i, pix_square_size[0] * j),
                                (pix_square_size[1], pix_square_size[0]),
                            ),
                        )
                    case GridPacMan.o:
                        pygame.draw.circle(
                            canvas,
                            (245, 161, 66),
                            (pix_square_size[1] * (i+0.5), pix_square_size[0] * (j+0.5)),
                            pix_square_size[1] / 5,
                        )
                    case GridPacMan.v:
                        pygame.draw.rect(
                            canvas,
                            (0, 0, 0),
                            pygame.Rect(
                                (pix_square_size[1] * i, pix_square_size[0] * j),
                                (pix_square_size[1], pix_square_size[0]),
                            ),
                        )
                    

        # First we draw the target
        pygame.draw.rect(
            canvas,
            (255, 0, 0),
            pygame.Rect(
                pix_square_size[0] * self._target_location[0], pix_square_size[1] * self._target_location[1],
                pix_square_size[0], pix_square_size[1],
            ),
        )
        # Now we draw the agent
        pygame.draw.circle(
            canvas,
            (255, 255, 0),
            ((self._agent_location[0] + 0.5) * pix_square_size[0], (self._agent_location[1] + 0.5) * pix_square_size[1]),
            pix_square_size[1] / 3,
        )

        if self.render_mode == "human":
            # The following line copies our drawings from `canvas` to the visible window
            self.window.blit(canvas, canvas.get_rect())
            pygame.event.pump()
            pygame.display.update()

            # We need to ensure that human-rendering occurs at the predefined framerate.
            # The following line will automatically add a delay to keep the framerate stable.
            self.clock.tick(self.metadata["render_fps"])
        else:  # rgb_array
            return np.transpose(
                np.array(pygame.surfarray.pixels3d(canvas)), axes=(1, 0, 2)
            )
    
    def close(self):
        if self.window is not None:
            pygame.display.quit()
            pygame.quit()

if __name__ == "__main__":
    test = GridPacMan()
    print(test.width, test.height)