Determining Input and Output for RL Model:

Input:
Coordinate input:
coords of ghost, pacman, cherry (all (x, y) coords for each)
map
  hard coded, possibly team env's job
  2D Array, each element representing what that square is (wall, valid road, etc.)



Output:
Direction Vector for where to go
(left, right, up, down)

(1, 0, 0, 0) - left
(0, 1, 0, 0) - right
(0, 0, 1, 0) - up
(0, 0, 0, 1) - down
