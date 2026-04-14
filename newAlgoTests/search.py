import copy
import heapq

from variables import *

# BFS search
import copy
import heapq

from variables import *

# BFS search
def bfs(grid, start, target, max_dist=float("inf")):
    visited = []
    queue = [(start, [])]

    while len(queue) > 0:
        nxt = queue.pop(0)
        visited.append(nxt[0])
        new_path = copy.deepcopy(nxt[1])
        new_path.append(nxt[0])
        loc = nxt[0]
        if type(target) is tuple:
            if target == loc:
                return new_path
        elif grid[loc[0]][loc[1]] in target:
            return new_path

        if grid[loc[0] + 1][loc[1]] in [o, e, O] and (loc[0] + 1, loc[1]) not in visited and len(new_path) <= max_dist:
            queue.append(((loc[0] + 1, loc[1]),new_path))
        if grid[loc[0] - 1][loc[1]] in [o, e, O] and (loc[0] - 1, loc[1]) not in visited and len(new_path) <= max_dist:
            queue.append(((loc[0] - 1, loc[1]),new_path))
        if grid[loc[0]][loc[1] + 1] in [o, e, O] and (loc[0], loc[1] + 1) not in visited and len(new_path) <= max_dist:
            queue.append(((loc[0], loc[1] + 1),new_path))
        if grid[loc[0]][loc[1] - 1] in [o, e, O] and (loc[0], loc[1] - 1) not in visited and len(new_path) <= max_dist:
            queue.append(((loc[0], loc[1] - 1),new_path))

    return None

# A* search
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astars(grid, start, target, max_dist=float("inf")):
    queue = []
    heapq.heappush(queue, (0, start, []))
    visited = set()
    visited.add(start)

    while queue:
        cost, loc, path = heapq.heappop(queue)
        new_path = copy.deepcopy(path)
        new_path.append(loc)

        if type(target) is tuple:
            if target == loc:
                return new_path
        elif grid[loc[0]][loc[1]] in target:
            return new_path

        neighbors = [
            (loc[0] + 1, loc[1]),
            (loc[0] - 1, loc[1]),
            (loc[0], loc[1] + 1),
            (loc[0], loc[1] - 1)
        ]

        for next_loc in neighbors:
            if (0 <= next_loc[0] < len(grid) and 0 <= next_loc[1] < len(grid[0]) and
                grid[next_loc[0]][next_loc[1]] in [o, e, O] and
                next_loc not in visited and len(new_path) <= max_dist):
                
                visited.add(next_loc)
                priority = cost + heuristic(next_loc, loc)
                # priority = cost + 1 # heuristic(next_loc, loc) is just 1
                heapq.heappush(queue, (priority, next_loc, new_path))

    return None