from graph import Flowchart


def flowchart_to_dash_elements(flowchart: Flowchart) -> list[dict]:
    elements = []
    
    # convert the current node objects into cytoscape nodes
    for node in flowchart.nodes.values():
        label = node.expression or node.type.value # will set the label to be an expression, if expression is empty (such as in start, or end,) it uses the node type as the label. gets it from the enum
        
        elements.append({
            "data": {
                "id" : node.id,
                "label" : label,
            },
            "classes" : node.type.value, # sets classes (which shape, color, stylying from stylesheet) to pick based on the value from enum 
        })
        
    for edge in flowchart.edges.values():
        label = ""
        edge_class = ""
        
        # check for true and false branches
        if edge.branch is True:
            label = "True"
            edge_class = "true"
        elif edge.branch is False:
            label = "False"
            edge_class = "false"
        elements.append({
            "data": {
                "id" : edge.id,
                "source" : edge.source,
                "target" : edge.target,
                "label" : label
            },
            "classes" : edge_class
        })
    return elements