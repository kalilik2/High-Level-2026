from env import ServerPacman
import time
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation

def visualize_observation(observation, ax):
    ax.clear()
    ax.set_xlim(0, 31)
    ax.set_ylim(0, 28)
    ax.yaxis.set_inverted(True)
    ax.set_xticks(np.arange(0, 31, 1))
    ax.set_yticks(np.arange(0, 28, 1))
    ax.grid(True)

    # Plot Pacbot position
    pacbot_pos = observation['pacbot_position']
    ax.plot(31 - pacbot_pos[0], pacbot_pos[1], 'go', label='Pacbot')  # Swap x and y

    # Plot ghost positions
    ghost_colors = {
        'red_ghost_position': 'r',
        'pink_ghost_position': 'pink',
        'blue_ghost_position': 'b',
        'orange_ghost_position': 'orange'
    }
    for ghost, color in ghost_colors.items():
        ghost_pos = observation[ghost]
        ax.plot(31 - ghost_pos[0], ghost_pos[1], 'o', color=color, label=ghost.split('_')[0].capitalize())  # Swap x and y

    # Add legend
    ax.legend()

def update(frame, env, ax):
    action = env.action_space.sample()  # Sample a random action
    observation, reward, done = env.step(action)
    visualize_observation(observation, ax)
    if done:
        env.reset()

env = ServerPacman()
observation = env.reset()

fig, ax = plt.subplots()
ani = FuncAnimation(fig, update, fargs=(env, ax), interval=300)

plt.show()