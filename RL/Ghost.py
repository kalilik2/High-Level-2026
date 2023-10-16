class Ghost():
    
    RED = 0
    BLUE = 1
    PINK = 2
    ORANGE = 3

    colors = [RED, BLUE, PINK, ORANGE]

    Frightened = 'F'
    Chase = 'C'
    Scatter = 'S'

    states = [Frightened, Chase, Scatter]

    def __init__(self, color) -> None:
        assert color in Ghost.colors
        self.color = color
        self.position = (0,0)
        self.state = Ghost.Chase
        
        match self.color:
            case Ghost.RED:
                self.position = (0,0) #TODO: determine correct position for each ghost
            case Ghost.BLUE:
                self.position = (0,0) #TODO: determine correct position for each ghost
            case Ghost.PINK:
                self.position = (0,0) #TODO: determine correct position for each ghost
            case Ghost.ORANGE:
                self.position = (0,0) #TODO: determine correct position for each ghost
    
    def next_pos(self, pac_pos):
        if (self.state == Ghost.Frightened):
            match self.color:
                case Ghost.RED:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.BLUE:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.PINK:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.ORANGE:
                    pass #TODO: determine correct algorithm for each ghost
        if (self.state == Ghost.Chase):
            match self.color:
                case Ghost.RED:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.BLUE:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.PINK:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.ORANGE:
                    pass #TODO: determine correct algorithm for each ghost
        if (self.state == Ghost.Scatter):
            match self.color:
                case Ghost.RED:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.BLUE:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.PINK:
                    pass #TODO: determine correct algorithm for each ghost
                case Ghost.ORANGE:
                    pass #TODO: determine correct algorithm for each ghost

    def set_state(self, state):
        assert state in Ghost.states
        self.state = state