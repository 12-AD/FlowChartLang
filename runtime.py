from copy import deepcopy
from enum import Enum


class RuntimeStatus(Enum): # enum to enforce all the correct states and make sure no wrong states are used in code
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
        self.output: list = []  # list for output to be printed in the GUI
        self.history: list[
            dict
        ] = []  # list for storing the execution history, used for debugging and determining possible infinite loops
        self.steps: int = 0  # number of steps the program has done
        self.status: RuntimeStatus = RuntimeStatus.IDLE  # status of the Runtime
        self.error: str | None = None  # text for the error that occured (if any)
        self.visited_states: set[tuple] = set()

    def set_variable(self, name: str, value):
        self.variables[name] = value

    def get_variable(self, name):
        if name not in self.variables:
            raise (NameError("That variable does not exist"))
        return self.variables[name]

    def add_output(self, value):
        self.output.append(value)

    def reset(self):  # to reset just run the initializing class again
        self.__init__()

    # save the current runtime before executing the next node,
    # deep copy prevents previous states from getting affected
    def update_history(self):
        self.history.append(
            {
                "steps": self.steps,
                "variables": deepcopy(
                    self.variables
                ),  # deep copy to avoid passing the address for the dict object
                "current_node": self.current_node,
                "output": deepcopy(self.output),
                "status": self.status,
                "error": self.error,
            }
        )
    # history acts like a stack, you can restore which pops the top out, 
    def restore(self) -> bool:
        if not self.history:
            return False  # nothing to restore

        state = self.history.pop()
        self.steps = state["steps"]
        self.variables = state["variables"]
        self.current_node = state["current_node"]
        self.output = state["output"]
        self.status = state["status"]
        self.error = state["error"]
        # remove this state (pop) since we stepped back
        self.visited_states.discard(
            (self.current_node, frozenset(self.variables.items()))
        )
        return True

    def is_repeated_state(
        self,
    ) -> bool:  # checks to see if the variables and nodes have been the same before, if so that means this is prob an infinite loop
        state = (self.current_node, frozenset(self.variables.items()))

        if state in self.visited_states:
            return True
        self.visited_states.add(state)
        return False
