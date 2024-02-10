#pragma once

#include <utility>
#include <vector>
#include <string>
#include <cmath>
#include "grid.h"
#include "PacmanState.h"
<<<<<<< HEAD
=======
#include "variables.h"
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

#include <queue>
#include <map>
#include <set>
#include <iostream>

using namespace std;

class Ghost {
public:
<<<<<<< HEAD
        
    enum Direction {
        right, up, left, down
    };
=======
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

    enum Color {
        red, blue, pink, orange
    };

    enum GhostState {
        frightened, chase, scatter
    };

    Ghost();
    Ghost(std::pair<int, int> ghostLoc, Direction ghostDir, Color ghostColor, GhostState ghostState);
    Ghost( Ghost & g);
<<<<<<< HEAD
        
    std::pair<int, int> getGhostLocation();
    // Ghost operator=(const Ghost& rhs);
=======

    void resetGhost();
        
    std::pair<int, int> getGhostLocation();
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

    Direction getGhostDirection();

    Color getGhostColor();

    GhostState getGhostState();

    void changeGhostState(GhostState new_state);
<<<<<<< HEAD


    // Ghost(std::pair<int, int> ghostLoc, std::pair<int, int> scatterLoc, std::pair<int, int> pacPos, Ghost::Direction facing, Ghost::GhostState state); 
    // GETTERS
=======
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    
    Direction getDirection( std::pair<int, int> prevPos, std::pair<int, int> newPos);
    std::vector<std::vector<int>> getGrid();
    Direction getterDirection();
    bool ghostInN();

    // CALCULATING FUNCTIONS, WILL MOST LIKELY MOVE TO DIFFERENT CLASS
    // THE PACMANSTATE::DIRECTION CAUSES ERRORS FOR NOW, BUT WE WILL FIX LATER
<<<<<<< HEAD
    std::pair<std::pair<int, int>, Ghost::Direction> get_move_based_on_target(std::pair<int, int> target);
    std::pair<std::pair<int, int>, Ghost::Direction> _get_next_pink_chase_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection);
    std::pair<std::pair<int, int>, Ghost::Direction> _get_next_red_chase_move(std::pair<int, int> pacbotPos);
    std::pair<std::pair<int, int>, Ghost::Direction> _get_next_orange_chase_move(std::pair<int, int> pacbotPos);
    std::pair<std::pair<int, int>, Ghost::Direction> _get_next_blue_chase_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection, Ghost red);
    vector<pair<int, int>> bfsPathSingle(pair<int, int> start, pair<int, int> goal, vector<vector<int>> grid);
    vector<pair<int, int>> getNeighborsGhost(pair<int, int> node, vector<vector<int>> grid);

    // UNFINISHED/DIFFERENT STATE
    // void /* some return type for get scatter move*/ get_next_scatter_move();
    std::pair<std::pair<int, int>, Direction> _get_next_scatter_move();
    std::pair<std::pair<int, int>, Ghost::Direction> _get_next_frightened_move();
    std::pair<std::pair<int, int> , Ghost::Direction > _get_next_state_move(std::pair<int, int> pacbotPos, PacmanState::Direction pacbotDirection, Ghost red_ghost);

    // UTILITY FUNCTIONS
    void ghostMove(std::pair<int, int> pair);
    double get_euclidian_distance(std::pair<int, int> pos_a, std::pair<int, int> pos_b);
    std::vector<std::pair<int, int>> find_possible_moves();
    bool is_move_legal(std::pair<int, int> move);
    
private:

    std::pair<int, int> curGhostLocation;
    Ghost::Direction direction_facing;
    Ghost::Color ghost_color;
    Ghost::GhostState current_ghost_state; //tells us what mode the ghosts are in (frightened, chase, scatter)        
=======
    std::pair<std::pair<int, int>, Direction> get_move_based_on_target(std::pair<int, int> target);
    std::pair<std::pair<int, int>, Direction> _get_next_pink_chase_move(std::pair<int, int> pacbotPos, Direction pacbotDirection);
    std::pair<std::pair<int, int>, Direction> _get_next_red_chase_move(std::pair<int, int> pacbotPos);
    std::pair<std::pair<int, int>, Direction> _get_next_orange_chase_move(std::pair<int, int> pacbotPos);
    std::pair<std::pair<int, int>, Direction> _get_next_blue_chase_move(std::pair<int, int> pacbotPos, Direction pacbotDirection, Ghost red);
    vector<pair<int, int>> bfsPathSingle(pair<int, int> start, pair<int, int> goal, vector<vector<int>> grid);
    vector<pair<int, int>> getNeighborsGhost(pair<int, int> node);

    // larger functions
    std::pair<std::pair<int, int>, Direction> _get_next_scatter_move();
    std::pair<std::pair<int, int>, Direction> _get_next_frightened_move();
    std::pair<std::pair<int, int> , Direction > _get_next_state_move(std::pair<int, int> pacbotPos, Direction pacbotDirection, Ghost red_ghost);

    // UTILITY FUNCTIONS
    void ghostMove(std::pair<int, int> move);
    double get_euclidian_distance(std::pair<int, int> pos_a, std::pair<int, int> pos_b);
    std::vector<std::pair<int, int>> find_possible_moves();
    bool is_move_legal(std::pair<int, int> move);

    
private:
    std::pair<int, int> curGhostLocation;
    Direction direction_facing;
    Ghost::Color ghost_color;
    Ghost::GhostState current_ghost_state; // (frightened, chase, scatter)        
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    std::pair<int, int> scatterLocation;
};
    

