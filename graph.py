from models import Node, Edge, NodeType

class Flowchart:
    def __init__(self):
        self.nodes: dict[str, Node] = {}
        self.edges: dict[str, Edge] = {}

    def add_node(self, node: Node):
        if node.id in self.nodes:
            raise ValueError("Node already exists")
        self.nodes[node.id] = node
    def remove_nodes(self, node_id: str):
        if node_id not in self.nodes:
            raise KeyError("Node can't be deleted since it doesn't exist")
        
        delete_q = []

        for edge_id, edge in self.edges.items(): # delete adjacent edges
            if edge.source == node_id or edge.target == node_id:
                delete_q.append(edge_id)
        for edge_id in delete_q:
            self.remove_edge(edge_id) 
        del self.nodes[node_id]
        