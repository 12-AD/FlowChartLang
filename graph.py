from models import Node, Edge, NodeType

class Flowchart:
    def __init__(self):
        self.nodes: dict[str, Node] = {}
        self.edges: dict[str, Edge] = {}

    # Node Functions

    def add_node(self, node: Node):
        if node.id in self.nodes:
            raise ValueError("Node already exists")
        self.nodes[node.id] = node

    def remove_node(self, node_id: str):
        if node_id not in self.nodes:
            raise KeyError("Node can't be deleted since it doesn't exist")
        
        delete_q = []

        for edge_id, edge in self.edges.items(): # delete adjacent edges
            if edge.source == node_id or edge.target == node_id:
                delete_q.append(edge_id)
        for edge_id in delete_q:
            self.remove_edge(edge_id) 
        del self.nodes[node_id]

    def get_node(self, node_id: str) -> Node:
        return self.nodes[node_id]

    # Edge Functions

    def add_edge(self, edge: Edge):
        if edge.source not in self.nodes:
            raise ValueError("Source node does not exist")
        if edge.target not in self.nodes:
            raise ValueError("Target node does not exist")
        if edge.id in self.edges:
            raise ValueError("Edge already exists")
        self.edges[edge.id] = edge
        
    def remove_edge(self, edge_id: str):
        del self.edges[edge_id]
    
    def get_edge(self, edge_id:str) -> Edge:
        return self.edges[edge_id]
    
    def get_outgoing_edges(self, node_id:str) -> list[Edge]:
        if node_id not in self.nodes:
            raise  KeyError("Node does not exist")
        outgoing = []
        
        for edge in self.edges.values():
            if edge.source == node_id:
                outgoing.append(edge)
        return outgoing

    def get_incoming_edges(self, node_id:str) -> list[Edge]:
            if node_id not in self.nodes:
                raise  KeyError("Node does not exist")
            incoming = []
            
            for edge in self.edges.values():
                if edge.target == node_id:
                    incoming.append(edge)
            return incoming
    
    def get_successors(self, node_id: str) -> list[Node]:
        successors = []
        
        for edge in self.get_outgoing_edges(node_id):
            successors.append(self.get_node(edge.target))
            
        return successors
    def get_predecessors(self, node_id: str) -> list[Node]:
            predecessors = []
            
            for edge in self.get_incoming_edges(node_id):
                predecessors.append(self.get_node(edge.source))
                
            return predecessors
    
    def get_start_node(self) -> Node:
        starting_nodes = []
        
        for node in self.nodes.values():
            if node.type == NodeType.START:
                starting_nodes.append(node)
        if len(starting_nodes) == 0:
            raise ValueError("No start node found")
        if len(starting_nodes) > 1:
            raise ValueError("Multiple start nodes found")
        return starting_nodes[0]
    
    def get_end_nodes(self) -> list[Node]:
        ends = []
        
        for node in self.nodes.values():
            if node.type == NodeType.END:
                ends.append(node)
        return ends
    
    def clear(self):
        self.edges.clear()
        self.nodes.clear()
                        