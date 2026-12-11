from graph import Flowchart
from models import NodeType
from runtime import RuntimeState, RuntimeStatus
from expression import evaluate_expression, execute_assignment

class Interpreter:
    def __init__(self, flowchart: Flowchart):
        self.flowchart = flowchart
        self.runtime = RuntimeState()
    def start(self):
        self.runtime.reset()
        starting_node = self.flowchart.get_start_node()
        self.runtime.current_node = starting_node.id
        self.runtime.status = RuntimeStatus.RUNNING
    def step(self):
        if self.runtime.status != RuntimeStatus.RUNNING:
            return 
        
        node = self.flowchart.get_node(self.runtime.current_node)
        
        self.runtime.update_history()
        
        
        match node.type:
            case NodeType.START:
                next_node = self.flowchart.get_next_node(node.id)
                self.runtime.current_node = next_node.id
            case NodeType.END:
                self.runtime.status = RuntimeStatus.FINISHED
                self.runtime.current_node = None
                
            case _:
                raise ValueError("unknown node type")
        self.runtime.steps += 1