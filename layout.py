import dash_bootstrap_components as dbc
import dash_cytoscape as cyto
from dash import dcc, html

from gui_utils import flowchart_to_dash_elements
from stylesheet import stylesheet

# right click menu items
CONTEXT_MENU = [
    {"id": "edit-expression", "label": "Edit expression", "availableOn": ["node"]},
    {"id": "connect-node", "label": "Connect node", "availableOn": ["node"]},
    {"id": "delete-node", "label": "Delete node", "availableOn": ["node"]},
    {"id": "delete-edge", "label": "Delete edge", "availableOn": ["edge"]},
]
DELAY = 1000

def create_layout(flowchart):
    # build gui using flowchart as parameter
    return html.Div([
        html.H1("FlowchartLang"),

        dbc.ButtonGroup([ # button group with the buttons that create the different nodes
            dbc.Button("Start", id="start", color="success"),
            dbc.Button("End", id="end", color="danger"),
            dbc.Button("Assignment", id="assignment", color="primary"),
            dbc.Button("Decision", id="decision", color="warning"),
            dbc.Button("Input", id="input", color="info"),
            dbc.Button("Output", id="output", color="secondary"),
            dbc.Button("Clear Flowchart", id="clear", color="danger"),
        ]),
        # buttons for controlling the runtime
        html.Hr(),
        dbc.ButtonGroup([
        dbc.Button("Run", id="run", color="success"),
        dbc.Button("Pause", id="pause", color="warning"),
        dbc.Button("Step Forward", id="step", color="primary"),
        dbc.Button("Step Back", id="step-back", color="primary"),
        dbc.Button("Stop", id="stop", color="danger"),
        dbc.Button("Reset", id="reset", color="secondary"),
        ]),
        
        
        # timer used to control speed of run
        dcc.Interval(
        id="execution-timer",
        interval=DELAY, # triggers a callback every 500ms 
        disabled=True,
        ),
        
        # display to show status, by defuault idle
        html.P("Idle", id="runtime-status"),
        

        # Dash stores the unfinished editor action in the browser:
        # - source node
        # - destination node
        # - editing_node (node currently having an expression edited)
        dcc.Store(id="editor-state"),

        # ------- modals (pop up menus) -------

        # https://www.dash-bootstrap-components.com/docs/components/modal/
        dbc.Modal([ # pop up menu for editing expressions
            dbc.ModalHeader("Edit expression", close_button=False),
            dbc.ModalBody(dbc.Input(id="expression", type="text")), # creates a text input to enter the node expression
            dbc.ModalFooter([
                dbc.Button("Cancel", id="cancel-expression", color="secondary"), # adds a cancel button and save button on the bottom
                dbc.Button("Save", id="save-expression", color="success"),
            ]),
        ], id="expression-modal", is_open=False, backdrop="static", keyboard=False), # give it the id "expression-modal", set it to be closed by default

        # pop up menu for true and false branch
        dbc.Modal([
            dbc.ModalHeader("True or False branch?", close_button=False), # when a branch is made from a conditional, this pop up asks if the user wants it to be a true or false branch
            dbc.ModalFooter([
                dbc.Button("True", id="branch-true", color="success"),
                dbc.Button("False", id="branch-false", color="danger"),
                dbc.Button("Cancel", id="cancel-branch", color="secondary"),
            ]),
        ], id="branch-modal", is_open=False, backdrop="static", keyboard=False), # give it the id "branch-modal", set it to be closed by default
        # pop up for inputting a value into an input node
        dbc.Modal([
            dbc.ModalHeader("Input", close_button=False),
            dbc.ModalBody([
                html.P(id="input-prompt"),
                dbc.Input(id="input-value", type="text"),
                html.P(id="input-error", style={"color": "red"}),
            ]),
            dbc.ModalFooter([
                dbc.Button("Cancel", id="cancel-input", color="secondary"),
                dbc.Button("Submit", id="submit-input", color="success"),
            ]),
        ], id="input-modal", is_open=False, backdrop="static", keyboard=False),
        # -------------------------------------

        # ------- cytoscape (graph-like UI component) -------
        cyto.Cytoscape(
            id="flowchart",
            elements=flowchart_to_dash_elements(flowchart), # pass the elements from the function in gui_utils that will convert the nodes into elements cytoscape can accept
            stylesheet=stylesheet, # use the stylesheet in the python file
            layout={"name": "breadthfirst", "directed": True},
            autoRefreshLayout=False,  # auto refresh off prevents nodes from auto sorting when a user creates a new one
            wheelSensitivity=0.2,
            contextMenu=CONTEXT_MENU, # pass the menu object created at the top
            style={"width": "100%", "height": "60vh", "backgroundColor": "#222222"},
        ),
        
        
        # creates the runtime display for variables, output, and errors
        dbc.Row([
            dbc.Col([
                html.H4("Variables"),
                html.Pre(id="variables-display"),
            ]),
            dbc.Col([
                html.H4("Output"),
                html.Pre(id="output-display"),
            ]),
        ]),
        html.P(id="error-display", style={"color": "red"}),
        
        
        
    ])
