stylesheet = [
    # ------ Default Node Styling ------
    # These properties apply to every node unless overridden
    {
        "selector": "node",
        "style": {
            "label": "data(label)",  # Get the label from the node's data
            "color": "#ffffff",  # Text color
            "background-color": "#303030",  # Node fill color
            "text-valign": "center",  # Vertical text alignment
            "text-halign": "center",  # Horizontal text alignment
            "font-size": "14px",
            "width": 140,
            "height": 50,
            "border-width": 2,
        },
    },

    # ------ Flowchart Node Types ------
    # Start: rounded rectangle with a green border
    {
        "selector": ".start",
        "style": {
            "shape": "round-rectangle",
            "border-color": "#00bc8c",
        },
    },
    # End: rounded rectangle with a red border
    {
        "selector": ".end",
        "style": {
            "shape": "round-rectangle",
            "border-color": "#e74c3c",
        },
    },
    # Assignment: rectangle representing a process or calculation
    {
        "selector": ".assignment",
        "style": {
            "shape": "rectangle",
            "border-color": "#3498db",
        },
    },
    # Decision: diamond representing a True or False condition
    {
        "selector": ".decision",
        "style": {
            "shape": "diamond",
            "border-color": "#f39c12",
            "width": 150,
            "height": 90,
        },
    },
    # Input: parallelogram representing user input
    {
        "selector": ".input",
        "style": {
            "shape": "rhomboid",
            "border-color": "#17a2b8",
        },
    },
    # Output: parallelogram representing program output
    {
        "selector": ".output",
        "style": {
            "shape": "rhomboid",
            "border-color": "#9b59b6",
        },
    },
    # ------ Default Edge Styling ------
    # Edges represent the direction of program execution.
    {
        "selector": "edge",
        "style": {
            "width": 2,  # Line thickness
            "line-color": "#888888",
            "target-arrow-color": "#888888",
            "target-arrow-shape": "triangle",  # Arrow points towards destination
            "curve-style": "bezier",  # Allows curved connections
        },
    },
    # true decision branch
    {
        "selector" : "edge.true",
        "style": {
            "label" : "data(label)",
            "color" : "#00bc8c",
            "line-color": "#00bc8c",
            "target-arrow-color" : "#00bc8c"
        },
    },
    # false decision branch
    {
            "selector" : "edge.false",
            "style": {
                "label" : "data(label)",
                "color" : "#e74c3c",
                "line-color": "#e74c3c",
                "target-arrow-color" : "#e74c3c"
        },
    },
     # Highlight selected edges
    {
    "selector": "edge:selected",
    "style": {
        "width": 4,
        "line-color": "#ffffff",
        "target-arrow-color": "#ffffff",
        },
    },   
    
    # ------ Selected Node Styling ------
    # Applied when the user selects a node on the canvas.
    {
        "selector": "node:selected",
        "style": {
            "border-color": "#ffffff",
            "border-width": 3,
        },
    },
]