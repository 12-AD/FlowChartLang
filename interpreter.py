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
        
        if node.type == NodeType.INPUT: # input is not complete yet, find some way of intergrating with GUI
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