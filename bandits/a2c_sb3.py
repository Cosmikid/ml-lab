import gymnasium as gym
from stable_baselines3 import A2C

env = gym.make("CartPole-v1")
model = A2C("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=50000)

# Test: run 5 episodes, print lengths
env = gym.make("CartPole-v1")
for i in range(5):
    obs, _ = env.reset()
    done = False
    steps = 0
    while not done:
        action, _ = model.predict(obs)
        obs, reward, terminated, truncated, _ = env.step(action)
        steps += 1
        done = terminated or truncated
    print(f"Episode {i + 1}: {steps} steps")
