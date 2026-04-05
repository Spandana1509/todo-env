class TodoEnv:
    def __init__(self, total_tasks):
        self.total_tasks = total_tasks
        self.completed = 0

    def reset(self):
        self.completed = 0
        return self.state()

    def state(self):
        return {
            "total": self.total_tasks,
            "completed": self.completed,
            "remaining": self.total_tasks - self.completed
        }

    def step(self, action):
        reward = 0

        if action == "complete":
            self.completed += 1
            reward = 1
        elif action == "skip":
            reward = -0.5

        done = self.completed == self.total_tasks

        return self.state(), reward, done