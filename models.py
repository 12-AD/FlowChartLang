import uuid
from enum import Enum


class NodeType(Enum): # enum to enfored node types and ensure no other types are used
    START = "start" 
    END = "end"
    ASSIGNMENT = "assignment"
    DECISION = "decision"
    INPUT = "input"
    OUTPUT = "output"

# calss for node, with represents one instruction in the flowchart
class Node:
    def __init__(self, node_type: NodeType, expression: str = ""):
        self.id = str(uuid.uuid4())
        self.type = node_type
        self.expression = expression

# class for edge, the arrowsi n the flowchart 
class Edge:
    def __init__(self, source: str, target: str, branch: bool | None = None):
        self.id = str(uuid.uuid4())
        self.source = source
        self.target = target
        self.branch = branch


"""
The branch is here because some conditionals break off into a True or False branch, 
this is here to identify if it's a true or false branch. None means it's a Branch that 
happens regardless of anything. Meaning it will go from A to B, doesn't matter if something is true or false
"""
