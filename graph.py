from models import Node, Edge, NodeType

class Flowchart:
    def __init__(self):
        self.nodes: dict[str, Node] = {}
        self.edges: dict[str, Edge] = {}
    def add_node(self, node: Node):
        if Node.id in self.nodes:
            