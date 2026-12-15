from stable_baselines3 import DQN
import gymnasium as gym

env = gym.make('CartPole-v1')
model = DQN('MlpPolicy', env, verbose=0)
model.learn(total_timesteps=50000)

results = []

for i in range(5):
    obs, _ = env.reset()
    done = False
    steps = 0
    while not done:
        action, _ = model.predict(obs)
        obs, _, terminated, truncated, _ = env.step(action)
        steps += 1
        done = terminated or truncated
    print(f'Episode {i+1}: {steps} steps')
    results.append((i, int(steps)))
EOF   

import csv
with open("dqn_results.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(['episode', 'eval_steps'])
    for ep, r in results:
        w.writerow([ep, r])
print(f"Saved {len(results)} rows to dqn_results.csv")
