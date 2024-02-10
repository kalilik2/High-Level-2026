import math
import random
import pygame
import numpy as np


class Ghost():

    RED = 0
    BLUE = 1
    PINK = 2
    ORANGE = 3

    WALL = 1
    UNTOUCHABLE = 5

    direction = {
        'right': np.array([1, 0]),
        'down': np.array([0, 1]),
        'left': np.array([-1, 0]),
        'up': np.array([0, -1]),
    }

    colors = [RED, BLUE, PINK, ORANGE]

    Frightened = 'F'
    Chase = 'C'
    Scatter = 'S'

    states = [Frightened, Chase, Scatter]

    # Position Constants
    red_init_pos = np.array([13,11])
    blue_init_pos = np.array([12, 15])
    pink_init_pos = np.array([14, 15])
    orange_init_pos = np.array([15, 15])
    respawn_pos = np.array([12,15])

    # Starting path list
    blue_init_path = [np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([12,14]),np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([12,14]),np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([12,14]),np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([12,14]),np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([13,15]),np.array([13,14]),np.array([13,13]),np.array([13,12]),np.array([13,11]),np.array([13,10])]
    pink_init_path = [np.array([14,13]),np.array([14,12]),np.array([14,11]),np.array([14,10])]
    orange_init_path = [np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([15,14]),np.array([15,13]),np.array([15,14]),np.array([15,15]),np.array([14,15]),np.array([14,14]),np.array([14,13]),np.array([14,12]),np.array([14,11]),np.array([14,10]),np.array([13,10]),np.array([12,10])]
    respawn_path_template = [np.array([12,13]),np.array([12,14]),np.array([12,15]),np.array([13,15]),np.array([13,14]),np.array([13,13]),np.array([13,12]),np.array([13,11]),np.array([13,10])]

    def __init__(self, color, mapping, pix_square_size) -> None:
        assert color in Ghost.colors
        self.color = color
        self.position = np.array([0, 0])
        self.state = Ghost.Chase
        self.mapping = mapping
        self.last_move = Ghost.direction['up']
        self.render_obj = None
        self.pix_square_size = pix_square_size
        self.rgb_color = None
        self.respawn_path = []
        self.start_path = []

        match self.color:
            case Ghost.RED:
                self.position = Ghost.red_init_pos
                self.rgb_color = (255, 0, 0)
            case Ghost.BLUE:
                self.position = Ghost.blue_init_pos
                self.rgb_color = (0, 255, 255)
                self.start_path += self.blue_init_path
            case Ghost.PINK:
                self.position = Ghost.pink_init_pos
                self.rgb_color = (255, 184, 255)
                self.start_path += self.pink_init_path
            case Ghost.ORANGE:
                self.position = Ghost.orange_init_pos
                self.rgb_color = (255, 184, 82)
                self.start_path += self.orange_init_path

        self.render_obj = pygame.Rect(
            (pix_square_size[1] * self.position[0],
             pix_square_size[0] * self.position[1]),
            (pix_square_size[1], pix_square_size[0]),
        )
        print(self.color)

    def reset(self):
        self.position = Ghost.respawn_pos
        self.render_obj = pygame.Rect(
            (self.pix_square_size[1] * self.position[0],
             self.pix_square_size[0] * self.position[1]),
            (self.pix_square_size[1], self.pix_square_size[0]),
        )
        self.state = Ghost.Scatter
        self.last_move = Ghost.direction['up']
        self.respawn_path += Ghost.respawn_path_template

    def trace_path_list(self,path_list:list):
        if (len(path_list) != 0):
            return path_list.pop(0)
        return np.array([-1,-1])

    def next_pos(self, pac_pos):
        # respawn path trace
        trace_pos = self.trace_path_list(self.respawn_path)
        if (trace_pos != np.array([-1,-1])).all():
            return trace_pos
        # starting behavior trace
        trace_pos = self.trace_path_list(self.start_path)
        if (trace_pos != np.array([-1,-1])).all():
            return trace_pos
        
        if (self.state == Ghost.Frightened):
            return self.get_next_frighten_position()

        if (self.state == Ghost.Chase):
            match self.color:
                case Ghost.RED:
                    return self.get_next_chase_red_position(pac_pos)
                case Ghost.BLUE:
                    return self.get_next_chase_blue_position(pac_pos)
                case Ghost.PINK:
                    return self.get_next_chase_pink_position(pac_pos)
                case Ghost.ORANGE:
                    return self.get_next_chase_orange_position(pac_pos)
        if (self.state == Ghost.Scatter):
            match self.color:
                case Ghost.RED:
                    return self.get_next_scatter_red_position()
                case Ghost.BLUE:
                    return self.get_next_scatter_blue_position()
                case Ghost.PINK:
                    return self.get_next_scatter_pink_position()
                case Ghost.ORANGE:
                    return self.get_next_scatter_orange_position()

    def get_next_frighten_position(self):
        possible_moves = self.get_possible_moves()
        new_move = random.choice(possible_moves)
        return np.add(new_move,self.position)

    def get_next_chase_red_position(self, pac_pos):
        return np.add(pac_pos, np.array([0, 0]))

    def get_next_chase_blue_position(self, pac_pos):
        return 2*np.subtract(pac_pos, self.position)

    def get_next_chase_pink_position(self, pac_pos):
        if (self.last_move == Ghost.direction['right']).all():
            return np.add(pac_pos, np.array([4, 0]))
        elif (self.last_move == Ghost.direction['down']).all():
            return np.add(pac_pos, np.array([0, 4]))
        elif (self.last_move == Ghost.direction['left']).all():
            return np.add(pac_pos, np.array([-4, 0]))
        elif (self.last_move == Ghost.direction['up']).all():
            return np.add(pac_pos, np.array([0, -4]))

    def get_next_chase_orange_position(self, pac_pos):
        diff = np.subtract(pac_pos, self.position)
        if (diff[0] >= 8 and diff[1] >= 8):
            return np.add(pac_pos, self.position)
        else:
            return self.get_next_scatter_orange_position()

    def get_next_scatter_red_position(self):
        scatter_location = np.array([26, 1])
        if (self.position == np.array([26, 1])).all():
            scatter_location = np.array([26, 5])
        if (self.position == np.array([26, 5])).all():
            scatter_location = np.array([21, 5])
        if (self.position == np.array([21, 5])).all():
            scatter_location = np.array([21, 1])
        if (self.position == np.array([21, 1])).all():
            scatter_location = np.array([26, 1])
        return scatter_location

    def get_next_scatter_blue_position(self):
        scatter_location = np.array([30, 26])
        if (self.position == np.array([30, 26])).all():
            scatter_location = np.array([30, 15])
        if (self.position == np.array([30, 15])).all():
            scatter_location = np.array([27, 15])
        if (self.position == np.array([27, 15])).all():
            scatter_location = np.array([27, 18])
        if (self.position == np.array([27, 18])).all():
            scatter_location = np.array([24, 18])
        if (self.position == np.array([24, 18])).all():
            scatter_location = np.array([24, 21])
        if (self.position == np.array([24, 21])).all():
            scatter_location = np.array([27, 21])
        if (self.position == np.array([27, 21])).all():
            scatter_location = np.array([27, 26])
        if (self.position == np.array([27, 26])).all():
            scatter_location = np.array([30, 26])
        return scatter_location

    def get_next_scatter_pink_position(self):
        scatter_location = np.array([1, 1])
        if (self.position == np.array([1, 1])).all():
            scatter_location = np.array([1, 6])
        if (self.position == np.array([1, 6])).all():
            scatter_location = np.array([5, 6])
        if (self.position == np.array([5, 6])).all():
            scatter_location = np.array([5, 1])
        if (self.position == np.array([5, 1])).all():
            scatter_location = np.array([1, 1])
        return scatter_location

    def get_next_scatter_orange_position(self):
        scatter_location = np.array([1, 30])
        if (self.position == np.array([1, 30])).all():
            scatter_location = np.array([12, 30])
        if (self.position == np.array([12, 30])).all():
            scatter_location = np.array([12, 27])
        if (self.position == np.array([12, 27])).all():
            scatter_location = np.array([9, 27])
        if (self.position == np.array([9, 27])).all():
            scatter_location = np.array([9, 24])
        if (self.position == np.array([9, 24])).all():
            scatter_location = np.array([6, 24])
        if (self.position == np.array([6, 24])).all():
            scatter_location = np.array([6, 27])
        if (self.position == np.array([6, 27])).all():
            scatter_location = np.array([1, 27])
        if (self.position == np.array([1, 27])).all():
            scatter_location = np.array([1, 30])
        return scatter_location

    def set_state(self, state):
        assert state in Ghost.states
        self.state = state

    def get_move_based_on_target(self, target):
        possible_moves = self.get_possible_moves()
        best_move = possible_moves[0]
        best_dist = self.euclidian_dist(
            target, np.add(self.position, possible_moves[0]))
        for move in possible_moves:
            dist = self.euclidian_dist(target, np.add(self.position, move))
            if dist < best_dist:
                best_move = move
                best_dist = dist
        return best_move

    def get_possible_moves(self):
        possible_moves = []
        for key in Ghost.direction:
            new_pos = np.add(self.position, Ghost.direction[key])
            if self.mapping[new_pos[0]][new_pos[1]] == Ghost.WALL:
                continue
            if self.mapping[new_pos[0]][new_pos[1]] == Ghost.UNTOUCHABLE and len(self.respawn_path) == 0 and len(self.start_path) == 0:
                continue
            possible_moves.append(key)
        result = []
        for key in possible_moves:
            result.append(Ghost.direction[key])
        reverse = -self.last_move
        removearray(result,reverse)
        return result

    def euclidian_dist(self, a, b):
        return math.sqrt((a[0]-b[0])**2 + (a[1] - b[1])**2)

    def move(self, mv):
        self.position = np.add(self.position, mv)
        self.last_move = mv
        self.render_obj = pygame.Rect(
            (self.pix_square_size[1] * self.position[0],
             self.pix_square_size[0] * self.position[1]),
            (self.pix_square_size[1], self.pix_square_size[0]),
        )


def removearray(L,arr):
    ind = 0
    size = len(L)
    while ind != size and not np.array_equal(L[ind],arr):
        ind += 1
    if ind != size:
        L.pop(ind)

if __name__ == "__main__":
    up = 0
    down = 1
    left = 2
    orange_start_path = [((15,17),up),((15,16),down),((15,15),down),((15,16),up),((15,17),up),
              ((15,16),down),((15,15),down),((15,16),up),((15,17),up),((15,16),down),
              ((15,15),down),((15,16),up),((15,17),up),((15,16),down),((15,15),down),
              ((15,16),up),((15,17),up),((15,16),down),((15,15),down),((15,16),up),
              ((15,17),up),((15,16),down),((15,15),down),((15,16),up),((15,17),up),
              ((15,16),down),((15,15),down),((15,16),up),((15,17),up),((15,16),down),
              ((15,15),down),((15,16),up),((15,17),up),((15,16),down),((15,15),down),
              ((14,15),left),((14,16),up),((14,17),up),((14,18),up),((14,19),up)]
    print(len(Ghost.orange_init_path))
    print(len(orange_start_path))
