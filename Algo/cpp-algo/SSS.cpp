#include "SSS.h"


vector<pair<int,int>> SSS::generatePath(int depth) {

    priority_queue<PacmanState*> final_positions;

    queue<PacmanState*> q;

    /* insert private member pacman */
    q.push(pacman_);

    while (!q.empty())
    {
        /* explore the node */
        PacmanState* explore = q.front();
        q.pop();
        /* grab all the possible placecs the explore node can go to */
        vector<pair<int, int>> neighbors = explore->getNeighbors();

        for (auto elem : neighbors)
        {
            PacmanState* p;
            p->parent_ = explore;

            /* do getters or copy constructor*/
            p->parent_ = explore;

            /* the new PacmanState should be almost identical to the parent except for new coord */
            
            p->update(elem); // updating all the private members like state, position, grid

            
            /* might need to do an if check to see if the position reaches a ghost and dies */

            if (p->getDepth() == depth)
            {
                /* need to write/figure out heuristics */
                p->calculateScore();
                final_positions.push(p);
            } else 
            {
                q.push(p);
            }
        }
    }
    //Path Finding part after we build queue
    //vector<PacmanState*> bestPath;
    vector<pair<int, int>> bestPathPositions;
    PacmanState* bestChild = final_positions.top();
    while (bestChild->getDepth() != 0)
    {
        pair<int, int> bestChildPosition = bestChild->getPosition();
        bestPathPositions.insert(bestPathPositions.begin(), bestChildPosition); // end->start, insert at beginning
        bestChild = bestChild->getParent();
    }
    pacman_ = bestChild; // set pacman to the best child for the next generate path call 
    return bestPathPositions;
}

