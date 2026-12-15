from ast import literal_eval
from keyword import iskeyword

from expression import evaluate_expression, execute_assignment
from graph import Flowchart
from models import NodeType
from runtime import RuntimeState, RuntimeStatus

# limit execution to 1000 steps in case a loop never ends
MAX_STEPS = 1000

# executes the flowchart by visiting nodes one at a time and updating the runtime
class Interpreter:
    def __init__(self, flowchart: Flowchart):
        self.flowchart = flowchart
        self.runtime = RuntimeState()
    
    # reset the previous execution and find the starting node
    def start(self):
        self.runtime.reset()
        try:    
            starting_node = self.flowchart.get_start_node()
            self.runtime.current_node = starting_node.id
            self.runtime.status = RuntimeStatus.RUNNING
        except ValueError as e:
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = str(e)
        
    def run(self): # this function is only used for testing, in the actual program GUI timer is used instead
        while self.runtime.status == RuntimeStatus.RUNNING:
            self.step()
            
    def step(self): # execute one step and store any errors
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
        
        # input nodes must wait for user input before continuing
        if node.type == NodeType.INPUT:
            name = node.expression.strip()
            if not name.isidentifier() or iskeyword(name): # here to make sure a user puts a variable in and not some expressions
                raise ValueError("invalid variable name for input ") 
            self.runtime.status = RuntimeStatus.WAITING_INPUT
            return
        
        # checks to see if the runtime is in a repeated state (to check for never ending loops)
        if self.runtime.is_repeated_state():
            self.runtime.status = RuntimeStatus.ERROR
            self.runtime.error = "infinite Loop Detected"
            return
        # save the current state before executing the node so we can step back
        self.runtime.update_history()
        # execute the instruction appropriate for each nodee type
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
            case NodeType.DECISION: # evaluate the condition, and follow the true or false branch 
                result = evaluate_expression(node.expression, self.runtime) # bool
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
        
        # validate the users input and assign it to a variable (which is the expression of the input node)
    def provide_input(self, text, resume=False):
        if self.runtime.status != RuntimeStatus.WAITING_INPUT:
            return

        node = self.flowchart.get_node(self.runtime.current_node)

        # convert the users text into an input safely without using eval(), uses ast literall eval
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

        if resume: # continue running automatically or pause if the user is steppign manually 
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