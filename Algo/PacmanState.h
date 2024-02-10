#pragma once

#include "variables.h"
#include "Ghost.h"
#include "grid.h"

#include <cstdlib>
#include <vector>
#include <iostream>
#include <string>
#include <cmath>
#include <utility>

using namespace std;

class PacmanState {

<<<<<<< HEAD
    private:
    
=======
private:
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
    Direction direction_;

    GameState game_state_;

    pair<int,int> position_;

    int pellets_;

    int cherries_;

    int powerups_;

    int freightened_time_;

    int cherry_time_;

    vector<vector<int>> grid_;

    float score_;

    Ghost red_;

    Ghost blue_;

    Ghost yellow_;

    Ghost orange_;

    int depth_;

    bool status_;

    PacmanState* parent_;
    
public:
    // DEFAULT Constructor
    PacmanState();

    PacmanState(GameState game_state, pair<int,int> position, int pellets, int cherries, int powerups, 
        Direction direction, int freightened_time, int cherry_time, vector<vector<int>> grid, double score, 
        Ghost red, Ghost blue, Ghost yellow, Ghost orange, int depth, bool status, PacmanState* parent);

    PacmanState(pair<int, int> pos);

    void setGameState(GameState game_state);

    void reset();

    bool getStatus();

    GameState getGameState();

<<<<<<< HEAD
    vector<pair<int, int>> getNeighbors();
=======
    vector<PacmanState*> getNeighbors();
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

    float calculateScore();

    void setDepth(int d);

    int getDepth();
<<<<<<< HEAD

    // PacmanState* (parent_);

    void operator=(const PacmanState& rhs) const;
=======

    void setPosition(pair<int, int> pos);

    pair<int, int> getPosition();

    PacmanState* getParent();
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d

    void operator=(const PacmanState& rhs);
};