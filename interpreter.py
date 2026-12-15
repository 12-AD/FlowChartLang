from ast import literal_eval
from keyword import iskeyword

from expression import evaluate_expression, execute_assignment
from graph import Flowchart
from models import NodeType
from runtime import RuntimeState, RuntimeStatus

MAX_STEPS = 1000


class Interpreter:
    def __init__(self, flowchart: Flowchart):
        self.flowchart = flowchart
        self.runtime = RuntimeState()
        
    def start(self):
        self.runtime.reset()
        try:    
            starting_node = self.flowchart.get_start_node()
            self.runtime.current_node = starting_node.id
            self.runtime.status = RuntimeStatus.RUNNING
        except ValueError as e:
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = str(e)
        
    def run(self): # this function whill likely be useless since a new one will be implemented using dash's timer
        while self.runtime.status == RuntimeStatus.RUNNING:
            self.step()
            
    def step(self):
        try:
            self._execute_step()
        except Exception as e:  # noqa: BLE001
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = str(e)
        
    def _execute_step(self):
        if self.runtime.status != RuntimeStatus.RUNNING:
            return 
        if self.runtime.steps>=MAX_STEPS:
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = "Max steps allowed reached"
            return
        
        node = self.flowchart.get_node(self.runtime.current_node)
        
        if node.type == NodeType.INPUT:
            name = node.expression.strip()
            if not name.isidentifier() or iskeyword(name): # here to make sure a user puts a variable in and not some expressions
                raise ValueError("invalid variable name for input ") 
            self.runtime.status = RuntimeStatus.WAITING_INPUT
            return
        
        
        if self.runtime.is_repeated_state():
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = "infinite Loop Detected"
            return
        self.runtime.update_history()
        
        match node.type:
            case NodeType.START:
                next_node = self.flowchart.get_next_node(node.id)
                self.runtime.current_node = next_node.id
            case NodeType.END:
                self.runtime.status = RuntimeStatus.FINISHED
                self.runtime.current_node = None
            case NodeType.ASSIGNMENT:
                execute_assignment(node.expression, self.runtime)
                next_node = self.flowchart.get_next_node(node.id)
                self.runtime.current_node = next_node.id
            case NodeType.DECISION:
                result = evaluate_expression(node.expression, self.runtime)
                next_node = self.flowchart.get_next_node(node.id, result)
                self.runtime.current_node = next_node.id
            case NodeType.OUTPUT:
                value = evaluate_expression(node.expression, self.runtime)
                self.runtime.add_output(value)
                next_node = self.flowchart.get_next_node(node.id)
                self.runtime.current_node = next_node.id
            case _:
                raise ValueError("unknown node type")
        self.runtime.steps += 1
    def provide_input(self, text, resume=False):
        if self.runtime.status != RuntimeStatus.WAITING_INPUT:
            return

        node = self.flowchart.get_node(self.runtime.current_node)

        # convert the user's text into a Python value without using eval().
        try:
            value = literal_eval(text or "")
        except (ValueError, SyntaxError):
            raise ValueError("Enter a number, True or False") from None

        if type(value) not in (int, float, bool):
            raise ValueError("Enter a number, True or False")

        next_node = self.flowchart.get_next_node(node.id)

        # save the runtime
        self.runtime.update_history()
        self.runtime.set_variable(node.expression.strip(), value)
        self.runtime.current_node = next_node.id
        self.runtime.steps += 1

        # clear the visited states because new user inputs can change the llop
        self.runtime.visited_states.clear()

        if resume:
            self.runtime.status = RuntimeStatus.RUNNING
        else:
            self.runtime.status = RuntimeStatus.PAUSED    
            
    def reset(self):
        self.runtime.reset()
        
    def stop(self):
        self.runtime.status = RuntimeStatus.STOPPED
        
    def pause(self):
        if self.runtime.status == RuntimeStatus.RUNNING:
            self.runtime.status = RuntimeStatus.PAUSED
    def resume(self):
        if self.runtime.status == RuntimeStatus.PAUSED:
            self.runtime.status = RuntimeStatus.RUNNING
            
    def step_back(self):
        if self.runtime.restore(): # if history isn't empty
            self.runtime.status = RuntimeStatus.PAUSED
            return True
        return False