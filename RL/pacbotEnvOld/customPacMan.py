import gym
from gym import spaces
import pygame
import numpy as np
from RL.pacbotEnvOld.ghostAgent import Ghost


class GridPacMan(gym.Env):
    # modes:
    normal = 0
    powerup = 1

    # Variables used in the arena grid
    I = 1  # wall
    o = 2  # pellet
    e = 3  # empty space
    O = 4  # powerpoint
    n = 5  # untouchable
    P = 6  # pacbot
    v = 7  # visited

    # grid containing the arena layout. It isn't in the right direction so rotation is needed.
    # Our coordinates have the (0,0) origin at the top left. Positive x direction is to the right, positive y direction is to the bottom
    mapping = np.rot90([
        [I, I, I, I, I, I, I, I, I, I, I, I, e, e, e, I,
            I, I, e, e, e, I, I, I, I, I, I, I, I, I, I],
        [I, o, o, o, o, I, I, O, o, o, o, I, e, e, e, I,
            v, I, e, e, e, I, o, o, o, o, o, O, o, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, I, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, I, I, I, o, I, I, I, I, I,
            I, I, I, I, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, o, o, o, o, o, o, o, o,
            o, o, o, o, o, o, o, o, o, o, o, o, o, o, I],
        [I, o, I, I, I, I, I, o, I, I, o, I, I, I, I, I,
            v, I, I, I, I, I, I, I, I, o, I, I, I, o, I],
        [I, o, I, I, I, I, I, o, I, I, o, I, I, I, I, I,
            v, I, I, I, I, I, I, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, I, I, o, v, v, v, v, v,
            v, v, v, v, I, I, o, o, o, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, I, v, I, I,
            I, I, I, v, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, I, v, I, n,
            n, n, I, v, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, o, o, o, I, I, o, o, o, o, I, I, v, I, n,
            n, n, I, v, v, v, o, I, I, o, o, o, o, o, I],
        [I, o, I, I, I, I, I, v, I, I, I, I, I, v, I, n,
            n, n, n, v, I, I, I, I, I, o, I, I, I, I, I],
        [I, o, I, I, I, I, I, v, I, I, I, I, I, v, I, n,
            n, n, n, v, I, I, I, I, I, o, I, I, I, I, I],
        [I, o, o, o, o, I, I, o, o, o, o, I, I, v, I, n,
            n, n, I, v, v, v, o, I, I, o, o, o, o, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, I, v, I, n,
            n, n, I, v, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, I, v, I, I,
            I, I, I, v, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, I, I, o, v, v, v, v, v,
            v, v, v, v, I, I, o, o, o, o, I, I, I, o, I],
        [I, o, I, I, I, I, I, o, I, I, o, I, I, I, I, I,
            v, I, I, I, I, I, I, I, I, o, I, I, I, o, I],
        [I, o, I, I, I, I, I, o, I, I, o, I, I, I, I, I,
            v, I, I, I, I, I, I, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, o, o, o, o, o, o, o, o,
            o, o, o, o, o, o, o, o, o, o, o, o, o, o, I],
        [I, o, I, I, o, I, I, I, I, I, o, I, I, I, I, I,
            I, I, I, I, I, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, I, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, o, o, o, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, I, I, o, I, I, o, I, I, o, I, e, e, e, I,
            v, I, e, e, e, I, o, I, I, o, I, I, I, o, I],
        [I, o, o, o, o, I, I, O, o, o, o, I, e, e, e, I,
            v, I, e, e, e, I, o, o, o, o, o, O, o, o, I],
        [I, I, I, I, I, I, I, I, I, I, I, I, e, e, e, I, I, I, e, e, e, I, I, I, I, I, I, I, I, I, I]], k=2)

    # defines all accepted render modes and setup the default render fps
    metadata = {"render_modes": ["human", "rgb_array"], "render_fps": 6}

    # Position constants
    agent_init_pos = np.array([14, 23])
    cherry_location = np.array([13, 17])
    pink_scatter_target = np.array([1, 1])
    blue_scatter_target = np.array([26, 29])
    red_scatter_target = np.array([26, 1])
    orange_scatter_target = np.array([0, 20])

    # Other constants
    max_pellet_count = 244
    state_swap_times = [35, 135, 170, 270, 295, 395, 420]
    #tate_swap_times = [l*2 for l in state_swap_times] #TODO: not sure if correct
    power_tick_max = 80
    cherry_tick_max = 20

    def __init__(self, render_mode=None) -> None:
        self.width = len(GridPacMan.mapping)  # width in number of nodes
        self.height = len(GridPacMan.mapping[0])  # height in number of nodes
        self.window_width = self.width * 20  # width of window in pixels
        self.window_height = self.height * 20  # height of window in pixels

        self.step_tick = 0
        self.state_tick = 0

        self.lives = 3
        self.total_pellet_count = GridPacMan.max_pellet_count
        self.state = GridPacMan.normal
        self.power_tick = 0

        self.cherry_on = False
        self.cherry_tick = 0

        # The data that the model will have access to when training
        self.observation_space = spaces.Dict(
            {
                "pacbot_position": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "pink_ghost_position": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "blue_ghost_position": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "orange_ghost_position": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "red_ghost_position": spaces.Box(0, self.width - 1, shape=(2,), dtype=int),
                "state": spaces.Discrete(2),
                "cherry_on": spaces.Discrete(2)
            }
        )

        self.action_space = spaces.Discrete(5)

        # All the actions that the model can do at each step: Right, Up, Left, and Down
        self._action_to_direction = {
            0: np.array([0, 0]),  # not moving
            1: np.array([1, 0]),  # right
            2: np.array([0, 1]),  # down
            3: np.array([-1, 0]),  # left
            4: np.array([0, -1]),  # up
        }

        # check that the render mode used is within the possible ones defined in metadata
        assert render_mode is None or render_mode in self.metadata["render_modes"]
        self.render_mode = render_mode

        # window and clock used for PyGame
        self.window = None
        self.clock = None

        self.build_ghosts()

    def build_ghosts(self):
        pix_square_size = (
            self.window_width / self.width,
            self.window_height / self.height
        )
        self.pink_ghost = Ghost(
            Ghost.PINK, GridPacMan.mapping, pix_square_size)
        self.pink_ghost.set_state(Ghost.Scatter)

        self.blue_ghost = Ghost(
            Ghost.BLUE, GridPacMan.mapping, pix_square_size)
        self.blue_ghost.set_state(Ghost.Scatter)

        self.red_ghost = Ghost(
            Ghost.RED, GridPacMan.mapping, pix_square_size)
        self.red_ghost.set_state(Ghost.Scatter)

        self.orange_ghost = Ghost(
            Ghost.ORANGE, GridPacMan.mapping, pix_square_size)
        self.orange_ghost.set_state(Ghost.Scatter)

        self.ghosts = [self.pink_ghost,self.red_ghost, self.blue_ghost, self.orange_ghost] 

    def _get_obs(self):
        return {
            "pacbot_position": self._agent_location,
            "pink_ghost_position": self.pink_ghost.position,
            "blue_ghost_position": self.blue_ghost.position,
            "orange_ghost_position": self.orange_ghost.position,
            "red_ghost_position": self.red_ghost.position,
            "state": self.state,
            "cherry_on": self.cherry_on
        }

    def _get_info(self):
        return {}

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        # fixed starting position
        self._agent_location = GridPacMan.agent_init_pos

        self.step_tick = 0

        self.lives = 3
        self.total_pellet_count = GridPacMan.max_pellet_count
        self.state = GridPacMan.normal
        self.power_tick = 0

        self.cherry_on = False
        self.cherry_tick = 0

        # not sure if needed. But the new starting sequence makes that the normal ghost reset would be seen as respawn. Full reset require rebuilding the ghosts
        self.build_ghosts()

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == "human":
            self._render_frame()

        return observation, info

    def agent_step_update(self, new_pos):
        match GridPacMan.mapping[new_pos[0], new_pos[1]]:
            case GridPacMan.o:
                # if PacBot goes on a pellet, reward increases and mark the space as empty
                GridPacMan.mapping[new_pos[0], new_pos[1]] = GridPacMan.v
                self._agent_location = new_pos
                self.total_pellet_count -= 1
                return 10 # reward in in-game points
            case GridPacMan.O:
                # if PacBot goes on a powerup, reward increases and mark the space as empty
                GridPacMan.mapping[new_pos[0], new_pos[1]] = GridPacMan.v
                self._agent_location = new_pos
                self.total_pellet_count -= 1
                self.state = GridPacMan.powerup
                self.power_tick = GridPacMan.power_tick_max
                for ghost in self.ghosts:
                    ghost.set_state(Ghost.Frightened)
                return 50
            case GridPacMan.v:
                self._agent_location = new_pos
        return 0

    def agent_ghost_collision_check(self, agent_move):
        reward = 0
        for ghost in self.ghosts:
            heads_on = (ghost.last_move == -agent_move).all()
            ghost_last_position = np.subtract(ghost.position, ghost.last_move)
            if (self._agent_location == ghost.position).all() or (heads_on and(self._agent_location == ghost_last_position).all()):
                if (self.state == GridPacMan.powerup):
                    ghost.reset()
                    reward += 200
                    continue
                self.lives -= 1
                for ghost in self.ghosts:
                    ghost.reset()
                self._agent_location = GridPacMan.agent_init_pos
                break
        return reward

    def state_swap_check(self):
        if self.state_tick in GridPacMan.state_swap_times:
            if self.ghosts[0].state == Ghost.Chase:
                print("swap to Scatter")
                for ghost in self.ghosts:
                    ghost.state = Ghost.Scatter
            else:
                print("swap to chase")
                for ghost in self.ghosts:
                    ghost.state = Ghost.Chase
            
                

    def step(self, action):
        direction = self._action_to_direction[action]

        new_pos = self._agent_location + direction

        reward = 0
        # validate the movement. Only allow if the PacBot is moving to an empty space or a space with pellet / powerup
        # Also make sure the PacBot won't get out of the arena
        if (new_pos[0] <= self.width - 1 and new_pos[0] >= 0 and new_pos[1] <= self.height - 1 and new_pos[1] >= 0):
            reward += self.agent_step_update(new_pos)

        # turn on cherry at set pellet counts
        if self.total_pellet_count == GridPacMan.max_pellet_count - 70 or self.total_pellet_count == GridPacMan.max_pellet_count - 170:
            self.cherry_on = True
            self.cherry_tick = GridPacMan.cherry_tick_max

        if (self._agent_location == GridPacMan.cherry_location).all() and self.cherry_on:
            reward += 100
            self.cherry_on = False
            self.cherry_tick = 0

        if self.cherry_tick > 0:
            self.cherry_tick -= 1
        else:
            self.cherry_on = False

        if self.power_tick > 0:
            self.power_tick -= 1
        else:
            self.state = GridPacMan.normal
            for ghost in self.ghosts:
                if (ghost.state != Ghost.Scatter):
                    ghost.state = Ghost.Chase

        if self.step_tick % 2 == 0:
            for ghost in self.ghosts:
                move = ghost.get_move_based_on_target(
                    ghost.next_pos(self._agent_location))
                ghost.move(move)
            if self.ghosts[0].state != Ghost.Frightened:
                self.state_swap_check()
                self.state_tick += 1


        reward += self.agent_ghost_collision_check(direction)

        terminated = False

        if self.lives <= 0 or self.total_pellet_count <= 0:
            terminated = True

        observation = self._get_obs()
        info = self._get_info()

        if self.render_mode == "human":
            self._render_frame()

        self.step_tick += 1

        return observation, reward, terminated, False, info

    def render(self):
        if self.render_mode == "rgb_array":
            return self._render_frame()

    def render_node(self, i, j, canvas, pix_square_size):
        match GridPacMan.mapping[i][j]:
            case GridPacMan.I:
                # draw walls as blue squares
                pygame.draw.rect(
                    canvas,
                    (31, 35, 105),
                    pygame.Rect(
                        (pix_square_size[1] * i,
                            pix_square_size[0] * j),
                        (pix_square_size[1], pix_square_size[0]),
                    ),
                )
            case GridPacMan.o:
                # draw pellets as orange circles
                pygame.draw.circle(
                    canvas,
                    (245, 161, 66),
                    (pix_square_size[1] * (i+0.5),
                        pix_square_size[0] * (j+0.5)),
                    pix_square_size[1] / 5,
                )
            case GridPacMan.O:
                # draw powerups as white circles
                pygame.draw.circle(
                    canvas,
                    (255, 255, 255),
                    (pix_square_size[1] * (i+0.5),
                        pix_square_size[0] * (j+0.5)),
                    pix_square_size[1] / 4,
                )
            case GridPacMan.v:
                # draw empty spaces as black squares, needed to overwrite the color of previous spaces after they have been traversed
                pygame.draw.rect(
                    canvas,
                    (0, 0, 0),
                    pygame.Rect(
                        (pix_square_size[1] * i,
                            pix_square_size[0] * j),
                        (pix_square_size[1], pix_square_size[0]),
                    ),
                )

    def _render_frame(self):
        # renders the visualization under human mode
        if self.window is None and self.render_mode == "human":
            pygame.init()
            pygame.display.init()
            self.window = pygame.display.set_mode(
                (self.window_width, self.window_height))
        if self.clock is None and self.render_mode == "human":
            self.clock = pygame.time.Clock()

        # Create the main canvas and fill with black
        canvas = pygame.Surface((self.window_width, self.window_height))
        canvas.fill((0, 0, 0))
        # Calculate the size of each node in pixels
        pix_square_size = (
            self.window_width / self.width,
            self.window_height / self.height
        )

        # fill the arena based on the arena mapping array
        for i in range(0, self.width):
            for j in range(0, self.height):
                self.render_node(i, j, canvas, pix_square_size)

        # draw the PacBot as yellow circle
        pygame.draw.circle(
            canvas,
            (255, 255, 0),
            ((self._agent_location[0] + 0.5) * pix_square_size[0],
             (self._agent_location[1] + 0.5) * pix_square_size[1]),
            pix_square_size[1] / 3,
        )

        # draw the ghosts
        for ghost in self.ghosts:
            if ghost.state == Ghost.Frightened:
                pygame.draw.rect(
                    canvas,
                    (0, 0, 255),
                    ghost.render_obj
                )
            else:
                pygame.draw.rect(
                    canvas,
                    ghost.rgb_color,
                    ghost.render_obj
                )

        if self.cherry_on:
            pygame.draw.circle(
                canvas,
                (255, 0, 0),
                ((GridPacMan.cherry_location[0] + 0.5) * pix_square_size[0],
                 (GridPacMan.cherry_location[1] + 0.5) * pix_square_size[1]),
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
    # can be used for testing the class internally
    print(GridPacMan.mapping)
    #print([l*2 for l in GridPacMan.state_swap_times])
