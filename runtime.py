from enum import Enum

class RuntimeStatus(Enum):
    IDLE = "idle"
    RUNNING = "running"
    PAUSED = "paused"
    WAITING_INPUT = "waiting input"
    FINISHED = "finished"
    ERROR = "error"
    STOPPED = "stopped"

class RuntimeState:
    def __init__(self):
        self.variables: dict = {}
        self.current_node: str | None = None
        self.output: list = [] # list for output to be printed in the GUI
        self.history: list = [] # list for storing the execution history, used for debugging and determining possible infinite loops
        self.steps: int = 0  # number of steps the program has done
        self.status: RuntimeStatus = RuntimeStatus.IDLE # status of the Runtime
        self.error: str | None = None # text for the error that occured (if any)
        
    def set_variable(self, name:str , value):
        self.variables[name] = value
        
    def get_variable(self, name): 
        if name not in self.variables:
            raise(NameError("That variable does not exist"))
        return self.variables[name]
    def add_output(self, value):
        self.output.append(value)
        
    def reset(self): # to reset just run the initializing class again
        self.__init__()