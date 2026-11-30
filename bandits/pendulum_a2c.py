import gymnasium as gym
from stable_baselines3 import A2C

env = gym.make("Pendulum-v1")
model = A2C("MlpPolicy", env, verbose=1)
model.learn(total_timesteps=500000)

# Test: run 5 episodes
env = gym.make("Pendulum-v1")
for i in range(5):
    obs, _ = env.reset()
    total_reward = 0
    done = False
    while not done:
        action, _ = model.predict(obs)
        obs, reward, terminated, truncated, _ = env.step(action)
        total_reward += reward
        done = terminated or truncated
    print(f"Episode {i + 1}: reward={total_reward:.1f}")
