#pragma once

#include "variables.h"
#include "grid.h"
#include "PacmanState.h"
#include "Ghost.h"

// #include "BFS.h"
// #include "AStar.h"

#include <vector>
#include <utility>
#include <queue>
#include <map>
#include <set>
#include <cmath>

class SSS {

    private:

        Ghost red_;

        Ghost blue_;

        Ghost yellow_;

        Ghost pink_;

        PacmanState* pacman_;

    public:
        vector<pair<int, int>> generatePath(int depth);

        SSS(); // defualt constructor, not used
        SSS(PacmanState * pac, Ghost red, Ghost blue, Ghost yellow, Ghost pink);
};