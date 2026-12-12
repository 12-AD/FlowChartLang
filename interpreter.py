from expression import evaluate_expression, execute_assignment
from graph import Flowchart
from models import NodeType
from runtime import RuntimeState, RuntimeStatus


class Interpreter:
    def __init__(self, flowchart: Flowchart):
        self.flowchart = flowchart
        self.runtime = RuntimeState()
        
    def start(self):
        self.runtime.reset()
        starting_node = self.flowchart.get_start_node()
        self.runtime.current_node = starting_node.id
        self.runtime.status = RuntimeStatus.RUNNING
        
    def run(self, max_steps : int = 1000): # set a max step variable to ensure loops don't do forever, freezing the program
        while self.runtime.status == RuntimeStatus.RUNNING:
            if self.runtime.steps >= max_steps: # give a steps error if max steps is reached
                self.runtime.status = RuntimeStatus.ERROR
                self.runtime.error = "Maximum steps allowed reached"
                return
            self.step()
            
        
    def step(self):
        if self.runtime.status != RuntimeStatus.RUNNING:
            return 
        
        node = self.flowchart.get_node(self.runtime.current_node)
        
        if node.type == NodeType.INPUT: # input is not complete yet, find some way of intergrating with GUI
            self.runtime.status = RuntimeStatus.WAITING_INPUT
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
    def rusume(self):
        if self.runtime.status == RuntimeStatus.PAUSED:
            self.runtime.status = RuntimeStatus.RUNNING