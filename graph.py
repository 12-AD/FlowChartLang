from models import Edge, Node, NodeType


# represents the graph using dictionaries for edges and nodes
# each node and edge will be a key value entry, where the key is an ID, and the value is the Node/edge object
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
        
        # collect the edges first 
        delete_q = []

        for edge_id, edge in self.edges.items():  # delete adjacent edges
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

    def get_edge(self, edge_id: str) -> Edge:
        return self.edges[edge_id]

    # return all edges that come from a node
    def get_outgoing_edges(self, node_id: str) -> list[Edge]:
        if node_id not in self.nodes:
            raise KeyError("Node does not exist")
        outgoing = []

        for edge in self.edges.values():
            if edge.source == node_id:
                outgoing.append(edge)
        return outgoing

    # get all edges that go to a node
    def get_incoming_edges(self, node_id: str) -> list[Edge]:
        if node_id not in self.nodes:
            raise KeyError("Node does not exist")
        incoming = []

        for edge in self.edges.values():
            if edge.target == node_id:
                incoming.append(edge)
        return incoming

    # find the nodes that can be reached from this node
    def get_successors(self, node_id: str) -> list[Node]:
        successors = []

        for edge in self.get_outgoing_edges(node_id):
            successors.append(self.get_node(edge.target))

        return successors

    # find nodes that connect to this node
    def get_predecessors(self, node_id: str) -> list[Node]:
        predecessors = []

        for edge in self.get_incoming_edges(node_id):
            predecessors.append(self.get_node(edge.source))

        return predecessors

    # flowchart must have one start node, and this finds it or raises an error 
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
    
    # -validate the outgoing edges of a node and map each branchg to its destination 
    # decision nodes use true or false, normal use None
    def _branch_targets(self, node_id: str) -> dict[bool | None, str]:
        node = self.get_node(node_id)
        edges = self.get_outgoing_edges(node_id)

        if node.type is NodeType.END: # check the end doesn't connect to anythign
            if edges:
                raise ValueError("end can't connect to other nodes")
            return {}

        if node.type is NodeType.DECISION: # check that every decision branch has 1 False and 1 True
            true_edges = [edge for edge in edges if edge.branch is True]
            false_edges = [edge for edge in edges if edge.branch is False]

            if len(edges) == 2 and len(true_edges) == len(false_edges) == 1:
                return {True: true_edges[0].target, False: false_edges[0].target}

            raise ValueError("decision must have exactly 1 true branch and 1 false branch")

        if len(edges) == 1 and edges[0].branch is None: # if there's only one, outgoing edge and the branch is None (meaning not a decision of any kind)
            return {None: edges[0].target}

        raise ValueError("this node needs exactly one unlableled edge")

    # determine the next node during execution
    def get_next_node(self, node_id: str, result: bool | None = None) -> Node | None:
        node = self.get_node(node_id)
        targets = self._branch_targets(node_id)

        if result is not None and type(result) is not bool: # check that is bool if it's not none
            raise ValueError("a branch result must be True or False.")
         
        if node.type is NodeType.END:
            if result is not None:
                raise ValueError("end shouldn't take a branch result")
            return None
        
        if node.type is NodeType.DECISION:
            if result is None:
                raise ValueError("decision must be true or false result")
        
        elif result is not None:
            raise ValueError("this node takes no branch results")

        return self.get_node(targets[result])

    # check every nodes outgoing conenctions and check for errors
    def validate_branches(self) -> dict[str, str]:
        errors = {}
        for node_id in self.nodes:
            try:
                self._branch_targets(node_id)
            except ValueError as error:
                errors[node_id] = str(error)
        return errors
