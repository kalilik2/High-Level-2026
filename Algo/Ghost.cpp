#include "Ghost.h"
<<<<<<< HEAD
    // do nothing

Ghost::Ghost() {}

Ghost::Ghost(std::pair<int, int> ghostLoc, Ghost::Direction ghostDir, Ghost::Color ghostColor, Ghost::GhostState ghostState) {
=======

// reset the ghosts within the box

Ghost::Ghost() {}

Ghost::Ghost(std::pair<int, int> ghostLoc, Direction ghostDir, Ghost::Color ghostColor, Ghost::GhostState ghostState) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    curGhostLocation = ghostLoc;
    direction_facing = ghostDir;
    ghost_color = ghostColor;
    current_ghost_state = ghostState;
    if (ghost_color == Ghost::Color::red) {
        scatterLocation = std::pair<int, int>(25, 32);
    } else if (ghost_color == Ghost::Color::blue) {
        scatterLocation = std::pair<int, int>(27, -1);
    } else if (ghost_color == Ghost::Color::pink) {
        scatterLocation = std::pair<int, int>(2, 32);
    } else if (ghost_color == Ghost::Color::orange) {
        scatterLocation = std::pair<int, int>(0, -1);
    }
}

Ghost::Ghost(Ghost & g){
    curGhostLocation = g.curGhostLocation;
    direction_facing = g.direction_facing;
    ghost_color = g.ghost_color;
    current_ghost_state = g.current_ghost_state;
    scatterLocation = g.scatterLocation;
}

<<<<<<< HEAD
=======
// reset function
void Ghost::resetGhost()
{
    // after a ghost has been eaten we will reset the ghost
    if (this->ghost_color == red)
    {
        this->curGhostLocation = {13, 11};
    } else if (this->ghost_color == blue)
    {
        this->curGhostLocation = {13, 12};
    } else if (this->ghost_color == pink)
    {
        this->curGhostLocation = {13, 13};
    } else if (this->ghost_color == orange)
    {
        this->curGhostLocation = {13, 14};
    }
    
    this->direction_facing = UP;
    this->current_ghost_state = chase;
}

>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
// several getters
pair<int, int> Ghost::getGhostLocation() {
    return curGhostLocation;
}

<<<<<<< HEAD
Ghost::Direction Ghost::getGhostDirection() {
=======
Direction Ghost::getGhostDirection() {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    return direction_facing;
}

Ghost::Color Ghost::getGhostColor() {
    return ghost_color;
}

Ghost::GhostState Ghost::getGhostState() {
    return current_ghost_state;
}

void Ghost::changeGhostState(Ghost::GhostState new_state) {
    current_ghost_state = new_state;
}

bool Ghost::ghostInN() {
    return (GRID[curGhostLocation.first][curGhostLocation.second] = 5);
}

<<<<<<< HEAD
void Ghost::ghostMove(std::pair<int, int> pair) {
    
    Ghost::Direction facing = getDirection(curGhostLocation, pair);
    if (facing == Ghost::Direction::up) {
        direction_facing = Ghost::Direction::up;
    } else if (facing == Ghost::Direction::left) {
        direction_facing = Ghost::Direction::left;
    } else if (facing == Ghost::Direction::right) {
        direction_facing = Ghost::Direction::right;
    } else if (facing == Ghost::Direction::down) {
        direction_facing = Ghost::Direction::down;
    }
    curGhostLocation = pair;
=======
void Ghost::ghostMove(std::pair<int, int> move) {
    Direction facing = getDirection(curGhostLocation, move);
    if (facing == Direction::UP) {
        direction_facing = Direction::UP;
    } else if (facing == Direction::LEFT) {
        direction_facing = Direction::LEFT;
    } else if (facing == Direction::RIGHT) {
        direction_facing = Direction::RIGHT;
    } else if (facing == Direction::DOWN) {
        direction_facing = Direction::DOWN;
    }
    curGhostLocation = move;
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
}

// we will move this to the state space search since this depends on the pacbot direction
// im starting to think all of harvards code is kinda janky for ghost cuz 
// this is probs not correct
<<<<<<< HEAD
std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_pink_chase_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection) {
    std::pair<int, int> pinkMove;
    if (pacbotDirection == PacmanState::Direction::up) {
        pinkMove.first = pacbotPos.first - 4;
        pinkMove.second = pacbotPos.second + 4;
    } else if (pacbotDirection == PacmanState::Direction::down) {
        pinkMove.first = pacbotPos.first;
        pinkMove.second = pacbotPos.second - 4;
    } else if (pacbotDirection == PacmanState::Direction::left) {
        pinkMove.first = pacbotPos.first - 4;
        pinkMove.second = pacbotPos.second;
    } else if (pacbotDirection == PacmanState::Direction::right) {
=======
std::pair<std::pair<int, int>, Direction> Ghost::_get_next_pink_chase_move(std::pair<int, int> pacbotPos, Direction pacbotDirection) {
    std::pair<int, int> pinkMove;
    if (pacbotDirection == Direction::UP) {
        pinkMove.first = pacbotPos.first - 4;
        pinkMove.second = pacbotPos.second + 4;
    } else if (pacbotDirection == Direction::DOWN) {
        pinkMove.first = pacbotPos.first;
        pinkMove.second = pacbotPos.second - 4;
    } else if (pacbotDirection == Direction::LEFT) {
        pinkMove.first = pacbotPos.first - 4;
        pinkMove.second = pacbotPos.second;
    } else if (pacbotDirection == Direction::RIGHT) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
        pinkMove.first = pacbotPos.first + 4;
        pinkMove.second = pacbotPos.second;
    }
    return get_move_based_on_target(pinkMove);

}
//potential parameter
// std::vector<std::vector<int>> grid, 
<<<<<<< HEAD
std::pair<std::pair<int, int> , Ghost::Direction > Ghost::_get_next_state_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection, Ghost red_ghost) {
    // std::cout << "entered get next state move" << std::endl;
    if (current_ghost_state == frightened) {
        // std::cout << "why freigtened" << std::endl;
        return _get_next_frightened_move();
    } else if (current_ghost_state == chase) {
        // std::cout << "we are in chase" << std::endl;
        if (getGhostColor() == Ghost::Color::orange) {
            // std::cout << "should be ornage" << std::endl;
            return _get_next_orange_chase_move(pacbotPos);
        } else if (getGhostColor() == Ghost::Color::blue) {
            // std::cout << "this is blue" << std::endl;
            return _get_next_blue_chase_move(pacbotPos, pacbotDirection, red_ghost);//fix this line, need to test first tho
        } else if (getGhostColor() == Ghost::Color::red) {
            // std::cout << "entered red chase move" << endl;
            return _get_next_red_chase_move(pacbotPos);
        } else if (getGhostColor() == Ghost::Color::pink) {
            // std::cout << "only entering else" << std::endl;
            return _get_next_pink_chase_move(pacbotPos, pacbotDirection);
        }
    } else {
        // std::cout << "why are you here" << endl;
=======
std::pair<std::pair<int, int> , Direction > Ghost::_get_next_state_move(std::pair<int, int> pacbotPos, Direction pacbotDirection, Ghost red_ghost) {
    if (current_ghost_state == frightened) {
        return _get_next_frightened_move();
    } else if (current_ghost_state == chase) {
        if (getGhostColor() == Ghost::Color::orange) {
            return _get_next_orange_chase_move(pacbotPos);
        } else if (getGhostColor() == Ghost::Color::blue) {
            return _get_next_blue_chase_move(pacbotPos, pacbotDirection, red_ghost);
        } else if (getGhostColor() == Ghost::Color::red) {
            return _get_next_red_chase_move(pacbotPos);
        } else if (getGhostColor() == Ghost::Color::pink) {
            return _get_next_pink_chase_move(pacbotPos, pacbotDirection);
        }
    } else {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
        return _get_next_scatter_move();
    }
    return {};
}


<<<<<<< HEAD
std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_blue_chase_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection, Ghost red){

    std::pair<int, int> bluezooms;
    if(pacbotDirection == PacmanState::up){
    bluezooms.first = pacbotPos.first - 2;
    bluezooms.second = pacbotPos.second + 2;
    }
    else if(pacbotDirection == PacmanState::down){
    bluezooms.first = pacbotPos.first;
    bluezooms.second = pacbotPos.second - 2;
    }
    else if(pacbotDirection == PacmanState::left){
    bluezooms.first = pacbotPos.first - 2;
    bluezooms.second = pacbotPos.second;
    }
    else if(pacbotDirection == PacmanState::right){
=======
std::pair<std::pair<int, int>, Direction> Ghost::_get_next_blue_chase_move(std::pair<int, int> pacbotPos, Direction pacbotDirection, Ghost red){

    std::pair<int, int> bluezooms;
    if(pacbotDirection == Direction::UP){
    bluezooms.first = pacbotPos.first - 2;
    bluezooms.second = pacbotPos.second + 2;
    }
    else if(pacbotDirection == Direction::DOWN){
    bluezooms.first = pacbotPos.first;
    bluezooms.second = pacbotPos.second - 2;
    }
    else if(pacbotDirection == Direction::LEFT){
    bluezooms.first = pacbotPos.first - 2;
    bluezooms.second = pacbotPos.second;
    }
    else if(pacbotDirection == Direction::RIGHT){
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    bluezooms.first = pacbotPos.first + 2;
    bluezooms.second = pacbotPos.second;
    }
    //Please change _get_next_red_chase_move() for current red ghost position
    bluezooms.first = bluezooms.first + (bluezooms.first - red.curGhostLocation.first); //make method to obtain the red ghost's current position
    bluezooms.second = bluezooms.second + (bluezooms.second - red.curGhostLocation.second); //Since the blue heavily relies on this red ghost position
    return get_move_based_on_target(bluezooms); 
}

// we will put this into the state class to have access to the pacbot location
<<<<<<< HEAD
std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_red_chase_move(std::pair<int, int> pacbotPos) {
    return get_move_based_on_target(pacbotPos);
}

std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_orange_chase_move(std::pair<int, int> pacbotPos) {
=======
std::pair<std::pair<int, int>, Direction> Ghost::_get_next_red_chase_move(std::pair<int, int> pacbotPos) {
    return get_move_based_on_target(pacbotPos);
}

std::pair<std::pair<int, int>, Direction> Ghost::_get_next_orange_chase_move(std::pair<int, int> pacbotPos) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    if (get_euclidian_distance(pacbotPos, curGhostLocation) < 8) {
        return _get_next_scatter_move();
    }
    return get_move_based_on_target(pacbotPos);
}

<<<<<<< HEAD
std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_scatter_move() {
    return get_move_based_on_target(scatterLocation);
}

std::pair<std::pair<int, int>, Ghost::Direction> Ghost::_get_next_frightened_move() {
    std::vector<std::pair<int, int>> possible = find_possible_moves();
    std::pair<int, int> rand_move = possible[rand() % possible.size()];
    Ghost::Direction direction = getDirection(curGhostLocation, rand_move);
    std::pair<std::pair<int, int> , Ghost::Direction> finalMove = {rand_move, direction};
    return finalMove;
}


    // fuckkkkkkkkkk i gotta do BFS
std::pair<std::pair<int, int>, Ghost::Direction> Ghost::get_move_based_on_target(std::pair<int, int> target) {
    // BFS does not model the ghost movement properly
    // i need to go back to euclidian but put the correct logic
    // first i need to ensure that the ghosts can never reverse during chase
    // also that they go in the right ordering

=======
std::pair<std::pair<int, int>, Direction> Ghost::_get_next_scatter_move() {
    return get_move_based_on_target(scatterLocation);
}

std::pair<std::pair<int, int>, Direction> Ghost::_get_next_frightened_move() {
    std::vector<std::pair<int, int>> possible = find_possible_moves();
    std::pair<int, int> rand_move = possible[rand() % possible.size()];
    Direction direction = getDirection(curGhostLocation, rand_move);
    std::pair<std::pair<int, int> , Direction> finalMove = {rand_move, direction};
    return finalMove;
}

std::pair<std::pair<int, int>, Direction> Ghost::get_move_based_on_target(std::pair<int, int> target) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    std::vector<std::pair<int, int>> possibleMoves = find_possible_moves();
    // check if any of the possible moves make the ghost reverse
    // if so, then delete
    std::pair<int, int> reversed;
<<<<<<< HEAD
    if (direction_facing == up) {
        reversed = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second - 1);
    } else if (direction_facing == down) {
        reversed = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second + 1);
    } else if (direction_facing == left) {
        reversed = std::pair<int, int>(curGhostLocation.first + 1, curGhostLocation.second);
    } else if (direction_facing == right) {
=======
    if (direction_facing == UP) {
        reversed = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second - 1);
    } else if (direction_facing == DOWN) {
        reversed = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second + 1);
    } else if (direction_facing == LEFT) {
        reversed = std::pair<int, int>(curGhostLocation.first + 1, curGhostLocation.second);
    } else if (direction_facing == RIGHT) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
        reversed = std::pair<int, int>(curGhostLocation.first - 1, curGhostLocation.second);
    }
    for (int i = 0; i < possibleMoves.size(); ++i) {
        if (possibleMoves.at(i).first == reversed.first && possibleMoves.at(i).second == reversed.second) {
            possibleMoves.erase(possibleMoves.begin() + i);
        }
    }
    // testing
    // for (int i = 0; i < possibleMoves.size(); ++i) {
    //     std::cout << possibleMoves.at(i).first << " " << possibleMoves.at(i).second << std::endl;
    // }
    

    std::vector<double> distances;
    for (std::pair<int, int> move: possibleMoves) {
        distances.push_back(get_euclidian_distance(target, move) );
    }
    double minDistance = distances[0];
    int index = 0;
    // if we will reach our target, if not take the next best route
    for (unsigned long i = 0; i < distances.size(); i++) {
        if (distances[i] < minDistance) {
            index = i;
            minDistance = distances[i];
        }
    }
<<<<<<< HEAD
    Ghost::Direction facing = getDirection(curGhostLocation, possibleMoves[index]);
    

    std::pair<std::pair<int, int> , Ghost::Direction> finalMove = {possibleMoves[index], facing};
=======
    Direction facing = getDirection(curGhostLocation, possibleMoves[index]);
    

    std::pair<std::pair<int, int> , Direction> finalMove = {possibleMoves[index], facing};
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    return finalMove;

    // std::vector<std::pair<int, int>> vect_ = bfsPathSingle(getGhostLocation(), target, grid);
    // vect_.erase(vect_.begin());
    // std::pair<int, int> toReturn = vect_.front();
    // Ghost::Direction direct;
    // if (toReturn.first == getGhostLocation().first) {
    //     if (toReturn.second < getGhostLocation().second) {
    //         direct = down;
    //     } else if (toReturn.second > getGhostLocation().second) {
    //         direct = up;
    //     }
    // } else if (toReturn.second == getGhostLocation().second) {
    //     if (toReturn.first < getGhostLocation().first) {
    //         direct = left;
    //     } else if (toReturn.first > getGhostLocation().first) {
    //         direct = right;
    //     }
    // }
    // std::pair<std::pair<int, int>, Ghost::Direction> finalMove = {toReturn, direct};
    // return finalMove;
}

vector<pair<int, int>> Ghost::bfsPathSingle(pair<int, int> start, pair<int, int> goal, vector<vector<int>> grid) {
    map<pair<int, int>, pair<int, int>> visited_nodes_to_parents = {};
    visited_nodes_to_parents[start] = make_pair(-1, -1); // start doesn't have a parent so we set it to (-1, -1)

    queue<pair<int, int>> queue;
    queue.push(start);

    while (!queue.empty()) {
        pair<int, int> current = queue.front();
        queue.pop();

        if (current == goal) { // current.x = goal.x && current.y = goal.y
        
            vector<pair<int, int>> path;

            while (current.first != -1 && current.second != -1) { // current != (-1, -1)
                path.insert(path.begin(), current);
                current = visited_nodes_to_parents[current];
            }

            return path;

        }

<<<<<<< HEAD
        vector<pair<int, int>> neighbors = getNeighborsGhost(current, grid);
=======
        vector<pair<int, int>> neighbors = getNeighborsGhost(current);
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

        for (pair<int, int> neighbor : neighbors) {
            if (visited_nodes_to_parents.find(neighbor) == visited_nodes_to_parents.end()) {
                visited_nodes_to_parents[neighbor] = current;
                queue.push(neighbor);
            }
        }  
    }

    return {};
}

<<<<<<< HEAD
vector<pair<int, int>> Ghost::getNeighborsGhost(pair<int, int> node, vector<vector<int>> grid) {
=======
vector<pair<int, int>> Ghost::getNeighborsGhost(pair<int, int> node) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    // grid range:
    // x : [0, 27]
    // y :[0, 30]

    vector<pair<int, int>> neighbors;

    neighbors.push_back(make_pair(node.first, node.second + 1)); // up
    neighbors.push_back(make_pair(node.first - 1, node.second)); // left
    neighbors.push_back(make_pair(node.first, node.second - 1)); // down
    neighbors.push_back(make_pair(node.first + 1, node.second)); // right
    
    int i = 0;
    while (i < neighbors.size()) {
        pair<int, int> neighbor = neighbors[i];
        int x = neighbor.first;
        int y = neighbor.second;
<<<<<<< HEAD
        if (x < 0 || x > 27 || y > 30 || y < 0 || grid[x][y] == I || grid[x][y] == e || grid[x][y] == n) {
=======
        if (x < 0 || x > 27 || y > 30 || y < 0 || GRID[x][y] == I || GRID[x][y] == e || GRID[x][y] == n) {
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
            neighbors.erase(neighbors.begin() + i);
        } 
        else {
            i++;
        }
    }
<<<<<<< HEAD

    return neighbors;
}

Ghost::Direction Ghost::getterDirection() {
    return direction_facing;
}

Ghost::Direction Ghost::getDirection(std::pair<int, int> prevPos, std::pair<int, int> newPos) {
        if (newPos.first > prevPos.first) {
            return Ghost::Direction::right;
        } else if (newPos.first < prevPos.first) {
            return Ghost::Direction::left;
        } else if (newPos.second > prevPos.second) {
            return Ghost::Direction::up;
        } else if (newPos.second < prevPos.second) {
            return Ghost::Direction::down;
=======
    return neighbors;
}

Direction Ghost::getterDirection() {
    return direction_facing;
}

Direction Ghost::getDirection(std::pair<int, int> prevPos, std::pair<int, int> newPos) {
        if (newPos.first > prevPos.first) {
            return Direction::RIGHT;
        } else if (newPos.first < prevPos.first) {
            return Direction::LEFT;
        } else if (newPos.second > prevPos.second) {
            return Direction::UP;
        } else if (newPos.second < prevPos.second) {
            return Direction::DOWN;
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
        }
        else {
            return direction_facing;
        }
    }

double Ghost::get_euclidian_distance(std::pair<int, int> pos_a, std::pair<int, int> pos_b) {
    double dx = pos_b.first - pos_a.first;
    double dy = pos_b.second - pos_a.second;
    return std::sqrt((dx*dx) + (dy*dy));
}

bool Ghost::is_move_legal(std::pair<int, int> move) {
<<<<<<< HEAD
    return (move != curGhostLocation && grid[move.first][move.second] != I && 
    grid[move.first][move.second] != n && 
    grid[move.first][move.second]  != e);
=======
    return (move != curGhostLocation && GRID[move.first][move.second] != I && 
    GRID[move.first][move.second] != n && 
    GRID[move.first][move.second]  != e);
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
} 
        
std::vector<std::pair<int, int>> Ghost::find_possible_moves() {
    
    std::pair<int, int> up = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second + 1); //up
    std::pair<int, int> left = std::pair<int, int>(curGhostLocation.first - 1, curGhostLocation.second); //left
    std::pair<int, int> down = std::pair<int, int>(curGhostLocation.first, curGhostLocation.second - 1); //down
    std::pair<int, int> right = std::pair<int, int>(curGhostLocation.first + 1, curGhostLocation.second); //right

    std::vector<std::pair<int, int>> possible;

    if (is_move_legal(up)) {
        possible.push_back(up);
    }
    if (is_move_legal(left)) {
        possible.push_back(left);
    }
    if (is_move_legal(down)) {
        possible.push_back(down);
    }
    if (is_move_legal(right)) {
        possible.push_back(right);
    }
    return possible;
}