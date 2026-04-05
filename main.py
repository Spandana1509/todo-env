from env import TodoEnv
level = input("Choose level (easy/medium/hard): ")
if level == "easy":
    env = TodoEnv(3)
elif level == "medium":
    env = TodoEnv(5)
else:
    env = TodoEnv(8)

state = env.reset()
print("Start:", state)

done = False

while not done:
    action = input("Enter action (complete/skip): ")
    state, reward, done = env.step(action)

    print("State:", state)
    print("Reward:", reward)

print("All tasks completed!")