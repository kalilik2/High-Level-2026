#include "PacmanState.h"


// DEFAULT Constructor
PacmanState::PacmanState() {
    game_state_ = GameState::base;
    position_ = PACBOT_STARTING_POSITION;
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
    status_ = true; // Alive
    parent_ = nullptr;
}


PacmanState::PacmanState(GameState game_state, pair<int,int> position, int pellets, int cherries, int powerups, 
    Direction direction, int freightened_time, int cherry_time, vector<vector<int>> grid, double score, 
    Ghost red, Ghost blue, Ghost yellow, Ghost orange, int depth, bool status, PacmanState* parent) {
        game_state_ = game_state;
        position_ = position;
        pellets_ = pellets;
        cherries_ = cherries;
        powerups_ = powerups;
        direction_ = direction;
        freightened_time_ = freightened_time;
        cherry_time_ = cherry_time;
        grid_ = grid;
        score_ = score;
        red_ = red;
        blue_ = blue;
        yellow_ = yellow;
        orange_ = orange;
        depth_ = depth;
        status_ = status; // Alive
        parent_ = parent;
} 

PacmanState::PacmanState(pair<int, int> pos) {
    
    direction_ = RIGHT; // based on prev pos and new pos
    position_ = pos; 

    parent_ = ;

    game_state_ = GameState::base; // depends


    pellets_ = 0;   // depends
    cherries_ = 0; // depends
    powerups_ = 0; // depends
    
    freightened_time_ = 0; // depends
    cherry_time_ = 0; // depends
    // grid
    score_ = 0.0; // depends
    red_;
    blue_;
    yellow_;
    orange_;
    depth_ = 0;
    status_ = true; // Alive
    
}

// before this function gets called we will set the new pacmanstate to the parent pacman state
PacmanState::update(pair<int, int> pos)
{
    // first grab the old position - position_
    // update to new pos - pos
    
    // set the new dir based off the two params
    
    // based off new pos, we can calculate the rest of the private members
    // call -> setGameState
}



void PacmanState::setGameState(GameState game_state) {
    game_state_ = game_state;
}


void PacmanState::reset() {
    game_state_ = GameState::base;
    position_ = PACBOT_STARTING_POSITION;
    direction_ = RIGHT;
    freightened_time_ = 0;
    cherry_time_ = 0;
    red_;
    blue_;
    yellow_;
    orange_;
    depth_ = 0;
    status_ = true; // Alive
    parent_ = nullptr;
}

bool PacmanState::getStatus() { return status_; }

void PacmanState::setDepth(int d) { depth_ = d; }

int PacmanState::getDepth() { return depth_; }

GameState PacmanState::getGameState() { return game_state_; }

<<<<<<< HEAD
vector<pair<int, int>> PacmanState::getNeighbors() {
 // TO DO
=======
vector<PacmanState*> PacmanState::getNeighbors() {
    vector<pair<int, int>> four_neighbors = { {position_.first + 1, position_.second}, {position_.first - 1, position_.second}, 
        {position_.first, position_.second + 1}, {position_.first, position_.second - 1}  };

    if (game_state_ == )
    
    for (auto elem : four_neighbors) {
        // check if the position is valid
        if (elem.first < 0 || elem.first > 27 || elem.second < 0 || elem.second > 27) {
            continue;
        }
        // if valid, create a new PacmanState and push it to the vector
    }
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
}

float PacmanState::calculateScore() {
 // TO DO
}


// PacmanState::PacmanState* (parent_) {

// }

<<<<<<< HEAD
void PacmanState::operator=(const PacmanState& rhs) const {

=======
void PacmanState::setPosition(pair<int, int> pos) {
    position_ = pos;
}

pair<int, int> PacmanState::getPosition() {
    return position_;
}

PacmanState* PacmanState::getParent() {
    return parent_;

}

void PacmanState::operator=(const PacmanState& rhs) {
    this->direction_ = rhs.direction_;

    this->game_state_ = rhs.game_state_;

    this->position_ = rhs.position_;

    this->pellets_ = rhs.pellets_;

    this->cherries_ = rhs.cherries_;

    this->powerups_ = rhs.powerups_;

    this->freightened_time_ = rhs.freightened_time_;

    this->cherry_time_ = rhs.cherry_time_;

    this->grid_ = rhs.grid_;

    this->score_ = rhs.score_;

    this->red_ = rhs.red_;

    this->blue_ = rhs.blue_;

    this->yellow_ = rhs.yellow_;

    this->orange_ = rhs.orange_;

    this->depth_ = rhs.depth_;

    this->status_ = rhs.status_;

    this->parent_ = rhs.parent_;
>>>>>>> 88a3e983d18987aea3b53d7bfd582dec4c46366d
}