#include "SSS.h"




vector<pair<int,int>> SSS::generatePath(int depth) {

    priority_queue<PacmanState> final_positions;

    queue<PacmanState> q;

    /* insert private member pacman */
    q.push(pacman_);

    while (!q.empty())
    {
        /* explore the node */
        PacmanState explore = q.front();
        q.pop();
        /* grab all the possible placecs the explore node can go to */
        vector<pair<int, int>> neighbors = explore.getNeighbors();

        for (auto elem : neighbors)
        {
            PacmanState p;
            /* do getters or copy constructor*/
            p.parent_ = &explore;
            p.game_state_ = explore.game_state_;
            
            /* might need to do an if check to see if the position reaches a ghost and dies */

            if (p.depth_ == depth)
            {
                /* need to write/figure out heuristics */
                p.calculateScore();
                final_positions.push(p);
            } else 
            {
                q.push(p);
            }
        }
    }
    vector<PacmanState> bestPath;
    PacmanState bestChild = final_positions.top();
    while (bestChild.depth_ != 0)
    {
        bestPath.push_back(0, bestChild);
        bestChild = bestchild->parent;
    }
    pacman_ = bestChild;
    return path;
}