from enum import Enum

class RuntimeStatus(Enum):
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    WAITING_INPUT = "waiting input"
    FINISHED = "finished"
    ERROR = "error"
