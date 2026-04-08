import random

class Agent:
    def __init__(self, name):
        self.name = name

    def status(self):
        return random.choice(["RUNNING", "IDLE", "ERROR"])
