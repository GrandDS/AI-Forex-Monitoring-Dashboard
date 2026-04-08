class Monitor:
    def check(self, agent):
        state = agent.status()
        return f"{agent.name}: {state}"
