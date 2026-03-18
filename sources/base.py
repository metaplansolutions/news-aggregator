from abc import ABC, abstractmethod
import time
import random

class BaseSource(ABC):
    def __init__(self, name: str, rate_limit_seconds: float = 2.0):
        self.name = name
        self.rate_limit = rate_limit_seconds

    @abstractmethod
    def fetch(self) -> list[dict]:
        pass

    def _wait(self):
        jitter = random.uniform(0, self.rate_limit * 0.5)
        time.sleep(self.rate_limit + jitter)
