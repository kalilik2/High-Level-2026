from serverPacman import ServerPacman
import time

env = ServerPacman()
observation = env.reset()
for _ in range(100):
    action = env.action_space.sample()  # Sample a random action
    observation, reward, done = env.step(action)
    print(observation)
    if done:
        break
    time.sleep(0.3)
    
env.close()
print("test ended")