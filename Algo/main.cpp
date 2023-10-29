#include "Ghost.h"
#include "PacmanState.h"

#include "SSS.h"

#include <iostream>

using namespace std;

int main() {

    PacmanState pac;

    Ghost red;

    Ghost blue;

    Ghost yellow;

    Ghost pink;

    GameState state = GameState::base;

    int lives = 3;

    while (lives > 0) {

        SSS obj = new SSS(pac, red, blue, yellow, pink, state);

        while (pacman.status == alive) {

            vector<pair<int,int>> path = obj.generatePath(4);

            // Feed to LL
            // pac = newPacmanState(/*retrieve info from server*/);
            // 4 ghosts = newGhost(/*retrieve info from server*/)

        }

        lives--;

        pac.reset();

        red.reset();

        blue.reset();

        yellow.reset();

        state = GameState::base;

    }

}