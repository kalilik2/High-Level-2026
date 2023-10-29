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

    private:
    
    enum Direction { RIGHT, UP, LEFT, DOWN };    

    enum GameState { BASE, CHERRYONE, CHERRYTWO, POWERUP, FREIGHTENED };

    PacmanState::GameState game_state_;

    pair<int,int> position_;

    int pellets_;

    int cherries_;

    int powerups_;

    PacmanState::Direction direction_;

    int freightened_time_;

    int cherry_time_;

    vector<vector<int>> grid_;

    double score_;

    Ghost red_;

    Ghost blue_;

    Ghost yellow_;

    Ghost orange_;

    int depth_;

    bool status_;

    PacmanState* parent_;

    
    public:

    // DEFAULT Constructor
    PacmanState() {
        game_state_ = BASE;
        position_ = make_pair(13, 13);
        pellets_ = 0;
        cherries_ = 0;
        powerups_ = 0;
        direction_ = RIGHT;
        freightened_time_ = 0;
        cherry_time_ = 0;
        // grid
        score_ = 0.0;
        red_;
        blue_;
        yellow_;
        orange_;
        depth_ = 0;
        status_ = true;
        parent_ = nullptr;
    }

    PacmanState(PacmanState::GameState game_state, pair<int,int> position, int pellets, int cherries, int powerups, PacmanState::Direction direction,

    int freightened_time_;

    int cherry_time_;

    vector<vector<int>> grid_;

    double score_;

    Ghost red_;

    Ghost blue_;

    Ghost yellow_;

    Ghost orange_;

    int depth_;

    PacmanState* parent_) {

    }

    bool operator=() const {

    }

    



};