from agent import Agent
from monitor import Monitor
from logger import log
import time

def run(cycles=10):
    agents = [Agent("Trader"), Agent("Analyzer"), Agent("Reporter")]
    monitor = Monitor()

    for cycle in range(1, cycles + 1):
        log(f"Cycle {cycle}")
        for agent in agents:
            log(monitor.check(agent))
        print("-" * 30)
        time.sleep(0.1)

if __name__ == "__main__":
    run()
